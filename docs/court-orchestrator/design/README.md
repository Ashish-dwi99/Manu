# Manu, court side: how it looks now and the screen set

Plan and design only. No app code changed. PR #6 stays a draft.

## How Manu looks today (screenshots current-1..3)
- Layout: white sheets on a hatched grey ground. Left rail with a courts tree. One centred column per page.
- Type: Geist for UI, Geist Mono for small labels, a serif for quoted orders. Display H1 on Today.
- It reads well for one advocate. It is calm and has little chrome.
- Today (current-1): a command box, then a list of listed items, then "Needs you". Case rows carry two or three small tags.
- Case page (current-2): one narrow column. Last order, To do, Liberty, then text tabs. The lower 60% of the page is empty at 1440 wide.
- Palette: near-white, ink, one terracotta accent (#c2673f) plus red, amber and green for status.

## Weak spots for a court
1. Everything is organised around "my" case and "my" tasks. There is no place where an entity appears.
2. Police, prosecution, prison, forensics show up only as free text inside order lines ("IO is directed to...").
3. Case rows use tags (URGENT, BAIL, DATA GAP, WOMAN). The tags say nothing about who is late.
4. The same order text appears twice on the Aamir Khan page (Last order and To do). Reads as noise.
5. No list by entity, no readiness check, no way for staff to record a word.
6. Accent is terracotta. Ashish has said twice he dislikes orange on other products. The mocks do not use it. Status colours are the only colour. Decision for Ashish: keep terracotta, or drop it for ink.

## Design rules used in the mocks
- One status mark per entity per case, with a different shape for each state, so colour is never the only signal: dot = confirmed, diamond = waiting, triangle = overdue, dashed ring = no word, dash = not needed.
- "No word" is never drawn as ready.
- Every status has a person, an as-of time and a basis. Opening any cell shows the quote.
- Short labels. No sentences on the main screens.
- Manu never contacts anyone. "Who to ask" shows the name and says to ask via the court.
- Advocate view stays as one tab on the case ("Advocate"), not a separate product.
- Protected identities show as "Name withheld".
- All data is fictional.

## Screens (mock-1 to mock-9, 1440x900; phone 390x844)
1. Week board: every listing, one column per entity (REG SRV POL FSL JAIL PROS HOSP DEF CUST WIT), and the blocker in words.
2. Case, Entities tab: ten cards, one per entity. Who, status, as-of, basis. Unused ones are dashed. Persons table below.
3. Entity inside a case (Police) with its event history, and the source panel open: basis, quote, as-of, what is not known, who reported it.
4. Entity across cases (Forensic lab): all cases waiting, oldest first.
5. Hearing readiness at T-72h: seven rows, one tap to open each.
6. Statutory clocks: bar, days left, "Verified" or "Not yet checked".
7. Record a word: court staff entry. Entity, word, date, heard from.
8. Phone: entity strip on top, cards below.
9. Empty and unknown states: no word, stale, not in this case, withheld, nothing listed.

## Honest limits
- Mocks are static HTML in a fresh stylesheet, not the Manu app. They use the same tokens (ink, sheet, Geist) but not its components.
- Only BNSS s.230 and s.479 style clocks are checked against law in the plan. Others show "Not yet checked".
- Which entities report on their own is unknown. Today every status comes from court staff typing a word (screen 7). The data research says police, prison and FSL systems are not reachable from outside.
- Screen 3's panel hides part of the page by design.
- The entity strip uses 3 to 4 letter codes. They need a user test with court staff.
- Delhi district court names are placeholders for a pilot not yet agreed.
