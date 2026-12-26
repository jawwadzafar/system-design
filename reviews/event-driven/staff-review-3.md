**Verdict: PASS**

Staff review 3 of `content/decisions/event-driven.md`, 2026-12-26. Re-read the
page and checked the decision picture's text, boxes and `desc` as source (not
rendered).

- **E5, rebuild destroying the view: fixed.** The log is checked first, with a
  load from the sender otherwise.
- **Replacement consumer: fixed.** It takes over the name, place and handled
  IDs.
- **Repeats: fixed.** "Must not take effect a second time."
- **Question 1 too wide: fixed.** It now says "a flow of several changes", and
  the short answer, summary, heading, picture, alt text, `desc` and self-checks
  agree.
- **"Sender's record": fixed.** Now "the sending consumer's record".

No new error in the changed text. E1 to E4 stay fixed.

## Note (no change required)

"Invoicing must charge the sender" could be read as a step that can refuse,
which would send the opening example to a coordinator. Step 34's self-check
says invoicing never refuses when it adds an invoice line. If the writer
touches the page again, "add an invoice line" in place of "charge the sender"
removes the doubt.
