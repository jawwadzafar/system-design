CREATE TABLE conversations(id bigint PRIMARY KEY, last_seq bigint NOT NULL DEFAULT 0);
CREATE TABLE members(conversation_id bigint, user_id bigint, joined_seq bigint NOT NULL DEFAULT 0,
  left_seq bigint, read_seq bigint NOT NULL DEFAULT 0, PRIMARY KEY(conversation_id,user_id));
CREATE INDEX members_by_user ON members(user_id);
CREATE TABLE messages(conversation_id bigint, seq bigint, sender_id bigint NOT NULL,
  client_id uuid NOT NULL, kind text NOT NULL DEFAULT 'msg', sent_at timestamptz NOT NULL DEFAULT now(), body text NOT NULL,
  PRIMARY KEY(conversation_id,seq), UNIQUE(conversation_id,sender_id,client_id));
CREATE FUNCTION send_message(c bigint, s bigint, cid uuid, txt text,
  OUT n bigint, OUT dup boolean, OUT recipients bigint[])
LANGUAGE plpgsql AS $$
BEGIN
  -- one sender at a time per conversation
  PERFORM 1 FROM conversations
    WHERE id = c FOR NO KEY UPDATE;
  SELECT seq INTO n FROM messages
    WHERE conversation_id = c
    AND sender_id = s AND client_id = cid;
  dup := FOUND;
  IF NOT dup THEN
    UPDATE conversations
      SET last_seq = last_seq + 1
      WHERE id = c RETURNING last_seq INTO n;
    -- members only; own message read
    UPDATE members SET read_seq = n
      WHERE conversation_id = c
      AND user_id = s AND left_seq IS NULL;
    IF NOT FOUND THEN
      RAISE 'not a member';
    END IF;
    INSERT INTO messages(conversation_id,
      seq, sender_id, client_id, body)
    VALUES (c, n, s, cid, txt);
  END IF;
  SELECT array_agg(user_id) INTO recipients
    FROM members
    WHERE conversation_id = c
    AND left_seq IS NULL
    AND joined_seq < n;
END $$;
-- users 1..200000; 4.5 million pairs, 10k groups of 100
INSERT INTO conversations SELECT g FROM generate_series(1,4510000) g;
INSERT INTO members(conversation_id,user_id)
  SELECT g, 1 + (g*2) % 200000 FROM generate_series(1,4500000) g;
INSERT INTO members(conversation_id,user_id)
  SELECT g, 1 + (g*2+1+ (g/100000)*2) % 200000 FROM generate_series(1,4500000) g;
INSERT INTO members(conversation_id,user_id)
  SELECT 4500000+g, 1 + (g*100+k) % 200000 FROM generate_series(1,10000) g, generate_series(0,99) k;
VACUUM (PARALLEL 0, ANALYZE);
