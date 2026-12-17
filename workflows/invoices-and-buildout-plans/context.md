# Context (as of Dec 17, 2026)

## Documents produced so far
| Date | Document | Client | Project | Shape |
|---|---|---|---|---|
| Dec 8, 2026 | Invoice INV 000009 | PACE Consulting Benefits & Pensions Ltd. | AI Admin Tool | 4 pages. Section 1: 20 deliverables in 5 groups. Section 2: annual platform, three payment options. 13% HST. |
| Dec 11, 2026 | Buildout Plan | PACE Consulting Benefits & Pensions Ltd. | GRS Bonus Optimizer | 3 pages. Section 1: 15 deliverables in 5 groups, numbered 01 to 15. Section 2: monthly upkeep. No prices. |

The PDFs themselves are client documents: keep them in the client's own files, not this repo. Their look is captured in `templates/clients/pace-consulting/DESIGN.md`.

## What the two PACE projects are
- **AI Admin Tool:** builds service briefs for each client group at 3, 6, 9 and 12 months from Pipedrive and carrier documents, with human approval, anomaly routing and meeting notes.
- **GRS Bonus Optimizer:** estimates PACE's Group Retirement Services bonuses from carrier rules, with a move simulator and suggested moves. Read-only connection to Pipedrive.

## Decisions already made (stated by the team)
- Build-out is complete when delivered, so a recurring "automation roadmap" line was removed from the annual scope. Later phases are not delivered inside the subscription.
- For the annual fee, the team liked these scope ideas: ongoing changes (template, carrier rules, new carriers, a bank of development hours), partnership and reporting (quarterly reviews, named account manager, annual roadmap session), support levels and security, and documentation limited to "updates to the user guide as new features ship". Monthly accuracy audits, training and the AI-model line were dropped.
- Usage should be stated explicitly (for example unlimited briefs at current volume) so open-ended AI cost is not a commitment.

## State of the Dec 8 invoice versus those decisions
The issued invoice shows Section 2 as one platform line plus "Support & updates: Included". The itemized annual scope above was discussed on Dec 15 but is **not** reflected in the PDF we have. See `improvements.md`.

## Source of the logic
This folder was written from (a) the two PDFs, (b) the Dec 15 discussion about adding value to the annual fee, and (c) the PACE 90-day review work. No written pricing policy exists yet, so anything marked inferred should be confirmed.
