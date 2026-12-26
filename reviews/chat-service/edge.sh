# retry after a join, join notice, removed member's list, sender's read position
P="psql -U postgres -At"
$P <<'SQL'
INSERT INTO conversations VALUES (9100001,0);
INSERT INTO members(conversation_id,user_id) VALUES (9100001,900001),(9100001,900002);
\echo first
SELECT * FROM send_message(9100001,900001,'00000000-0000-0000-0000-000000000009','hi');
\echo user 900003 joins
BEGIN;
UPDATE conversations SET last_seq = last_seq + 1 WHERE id = 9100001;
INSERT INTO members(conversation_id,user_id,joined_seq,read_seq) VALUES (9100001,900003,2,2);
INSERT INTO messages(conversation_id,seq,sender_id,client_id,kind,body)
  VALUES (9100001,2,900003,gen_random_uuid(),'joined','');
COMMIT;
\echo retry
SELECT * FROM send_message(9100001,900001,'00000000-0000-0000-0000-000000000009','hi');
\echo log
SELECT seq, kind FROM messages WHERE conversation_id = 9100001 ORDER BY seq;
\echo user 900002 leaves at 3, then 900001 sends
BEGIN;
UPDATE conversations SET last_seq = last_seq + 1 WHERE id = 9100001;
UPDATE members SET left_seq = 3 WHERE conversation_id = 9100001 AND user_id = 900002;
INSERT INTO messages(conversation_id,seq,sender_id,client_id,kind,body)
  VALUES (9100001,3,900002,gen_random_uuid(),'left','');
COMMIT;
SELECT n, recipients FROM send_message(9100001,900001,gen_random_uuid(),'x');
\echo list for the removed user: id, last, left, read, joined
SELECT c.id, coalesce(m.left_seq, c.last_seq), m.left_seq IS NOT NULL, m.read_seq, m.joined_seq FROM members m JOIN conversations c ON c.id = m.conversation_id WHERE m.user_id = 900002;
\echo sender read position
SELECT read_seq FROM members WHERE conversation_id = 9100001 AND user_id = 900001;
\echo removed user sends
SELECT * FROM send_message(9100001,900002,gen_random_uuid(),'x');
SELECT last_seq FROM conversations WHERE id = 9100001;
SQL
