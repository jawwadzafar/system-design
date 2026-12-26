**Verdict: PASS**

# Staff review 4: a notification service

Checked only the added design details. No error found.

- `category` set from the kind (step 4): agrees with the claim and the clean-up.
- All-user breach notices as bulk (step 4): sound; they are neither urgent nor
  resent, as stated.
- Any worker runs the clean-up every few seconds (step 5): safe when two run it,
  and the 60 second rule still holds.
- Claim batch size (step 5): consistent with "claim only what you can start".
- Blocked sends marked `suppressed` (step 7): sound.
- Step lead-ins: still match their steps.

Note only: the states picture and its alt text show `suppressed` from the claim
check, not from `sending`, where the suppression list now puts it.
