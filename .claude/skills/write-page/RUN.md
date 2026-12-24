# Writing and drawing a page in one run

From wave 1 on, one agent writes a page and draws its pictures. Given a slug,
a title, a type (`decision` or `drill`) and an area id, do this in order.

1. Read `.claude/agents/writer.md` and `.claude/skills/write-page/SKILL.md`,
   including its "Lessons from review rounds", and every document they name.
   The exemplar `content/decisions/add-a-cache.md` is the model for shape,
   length, voice and level.
2. Read the notes in `research/<slug>/`. State as fact only what they mark as
   verified. You have no web access on purpose: no WebFetch, no WebSearch, and
   no filling gaps from memory. Where the notes say something could not be
   sourced, leave it out or say plainly that we have no trustworthy number.
3. Write `content/decisions/<slug>.md` (or `content/drills/<slug>.md`).
4. Act as diagrammer: read `.claude/agents/diagrammer.md`,
   `.claude/skills/make-diagram/SKILL.md` and `docs/visual-standard.md`. Add
   the visuals the page needs, usually two or three: one in "In plain words",
   the decision in one picture, one more only if it earns its place. SVG files
   go in `content/assets/<slug>/`. Mermaid only for a plain top-to-bottom
   flowchart.
5. Run `python3 scripts/check-content.py <slug>`. Fix every ERROR; notes are
   advisory. Set `minutes` to what it prints.
6. Run `scripts/shots.sh decisions/<slug>` (or `drills/<slug>`) and look at
   the PNG slices in `site/.shots/` with the Read tool: every slice with a
   diagram or table, light and dark. Fix anything unreadable, overflowing,
   touching a border or wrong, and run it again.

Rules:

- Edit only the page file and files under `content/assets/<slug>/`. No git.
- Front matter: `status: in-review`, both gates `pending`, `last_reviewed`
  today.
- Link to another Loadbearing page only if its file exists in `content/` and
  its status is `published`; mention others in words without a link.
- Never write "holds up". No em dashes. No real IP addresses, e-mail
  addresses or home-directory paths, including inside URLs. Do not write
  four-part dotted numbers such as a documentation section number with four parts: the
  leak scanner reads them as IP addresses.

Reply in under 120 words: word count, the diagrams made, claims left out as
unverified, and what the fact checker should look at hardest.

## On a revision

Read the latest `reviews/<slug>/fact-check-N.md` and `comprehension-N.md`.
Apply every fact-check fix exactly as worded, in the text, SVGs, alt text and
ledger. Address every `slowing` and `blocking` comprehension finding without
adding a claim the notes do not verify. Stay inside the budgets, re-run the
check, and re-run the screenshots if a picture changed. Reply with what you
did for each unsupported claim, which findings you left and why, and the word
count.
