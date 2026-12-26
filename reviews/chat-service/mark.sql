\set c random(1, 4500000)
UPDATE members SET read_seq = greatest(read_seq, 1) WHERE conversation_id = :c AND user_id = 1 + (:c*2) % 200000;
