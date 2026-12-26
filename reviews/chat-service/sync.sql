\set u random(1, 200000)
SELECT c.id, coalesce(m.left_seq, c.last_seq), m.left_seq IS NOT NULL, m.read_seq, m.joined_seq FROM members m JOIN conversations c ON c.id = m.conversation_id WHERE m.user_id = :u;
