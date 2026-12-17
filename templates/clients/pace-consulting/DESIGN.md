# PACE Consulting: document design

Applies to every document SentraVoice sends PACE Consulting Benefits & Pensions Ltd. Built from the Dec 2026 AI Admin Tool Invoice (INV 000009) and the GRS Bonus Optimizer Buildout Plan. **Keep it identical across documents so PACE sees one system.**

## Files
| File | Use |
|---|---|
| `styles.css` | All tokens and components. Edit here only. |
| `invoice.html` | Invoice template (4 pages in the example) |
| `buildout-plan.html` | Buildout plan / scope of work template (3 pages) |
| `fonts/` | Source Serif 4 and IBM Plex Sans (OFL licensed) |

Render to PDF: `google-chrome --headless --no-pdf-header-footer --print-to-pdf=out.pdf invoice.html`

## Page
US Letter, 0.6 in side margins, white background, single column. Sender is always SentraVoice; recipient is always PACE Consulting Benefits & Pensions Ltd., Toronto, Ontario.

## Color
| Token | Hex | Use |
|---|---|---|
| ink | `#15212b` | Text, heavy rules |
| muted | `#5b6873` | Descriptions, labels, notes |
| faint | `#89929a` | Item numbers, counts |
| rule | `#dfe5e8` | Hairlines between items |
| panel | `#f1f5f4` | Summary panel background |
| accent | `#1d5a4c` | Amounts, group names, big numbers (the only accent color) |

## Type
- **Source Serif 4**: brand name (semibold 15pt), document title (20pt), section titles and totals (14pt), big summary number (22pt, accent).
- **IBM Plex Sans**: everything else. Body 8.6pt, item descriptions 7.6pt muted, labels 6.6pt uppercase with wide tracking.

## Structure
1. **Masthead**: SentraVoice (name, site and email, HST number on invoices only) left; document title and `reference · project name` right. Heavy 1.5pt ink rule below.
2. **Meta row**: three uppercase-label columns. Invoice: Invoice no., Invoice date, Bill to. Plan: Project, Based on, Prepared for.
3. **Summary panel**: tinted box. Left: label, large accent figure, one short note. Right: ruled key/value rows (invoice: the two sections; plan: groups with deliverable counts plus "Upkeep, from launch").
4. **Sections**: heavy rule, "SECTION n" eyebrow, serif title, accent total on the right, short muted intro.
5. **Items**: grouped under accent uppercase group headers. Bold title, one to three muted lines of plain-language scope. Invoice shows the amount right-aligned; plan numbers deliverables `01, 02...` continuously and shows **no prices**.
6. **Closing**: invoice ends with the payment-option table (all at once / twice a year / quarterly, before tax, HST, total) then three columns: Payment terms, Annual platform, Taxes. Plan ends with Connects to, Who sees what, Built from.
7. **Colophon**: hairline, "SentraVoice, Toronto, Ontario" left, email right.

## Content rules
- Amounts in CAD as `$00,000.00`; Ontario HST 13% shown as its own line.
- Invoice reference format `INV 000009` (zero padded, six digits), numbered in sequence.
- Dates written `December 8, 2026`.
- Section 1 is the one-time buildout; Section 2 is the recurring platform (invoice) or upkeep (plan).
- Describe what PACE gets in plain language; no internal jargon or tool brand names unless PACE uses them (Pipedrive, carriers).
- Keep a group together on a page where possible; a new section may start a new page.

## Open questions
- No PACE logo appears on the examples, so none is used. Add one to the masthead only if PACE asks.
- Fonts were matched from the PDFs' embedded names; confirm they are the intended brand fonts.
