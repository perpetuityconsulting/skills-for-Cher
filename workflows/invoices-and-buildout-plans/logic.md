# Logic

Rules observed in the current documents (the PACE invoice dated Dec 8, 2026 and the PACE buildout plan dated Dec 11, 2026) plus decisions the team has stated. Rules marked *(inferred)* come from reading the documents, not from a stated policy. Confirm or correct them.

## 1. Document roles
- **Buildout plan** = scope of work. No prices. Shows deliverable counts.
- **Invoice** = the same scope with prices, tax and payment terms.
- They share one structure so the client sees one system. Deliverable names and wording should match between them.

## 2. Two-section model
- **Section 1: Buildout.** One-time build, all deliverables, priced before tax.
- **Section 2: Recurring.** Invoice: annual platform. Plan: monthly upkeep. Billed from launch.
- Anything outside the scope is "Additional work", quoted before work begins (plan item S2).
- Later-phase or future work (for example prospecting support) is stated as "scoped separately", not priced in.

## 3. Structure rules
- 3 to 6 groups, each with a name in capitals, then numbered deliverables.
- Plan numbering is continuous across groups (01, 02, 03...). Section 2 items are S1, S2.
- Every plan closes with a delivery and verification group: quality checks against real data, hosting and access control, rollout and documentation.
- Intro and summary state counts ("Twenty deliverables in five groups"). **Counts must equal the actual items.**
- Footer on the plan: Connects to / Who sees what / Built from. Footer on the invoice: Payment terms / Annual platform / Taxes.

## 3b. Item description rules
- One to four sentences, plain language, written about what the client gets.
- Name real systems and documents the client uses (Pipedrive, carrier reports) and give one concrete example where it helps ("six 3 month briefs and twelve 6 month briefs").
- State boundaries: "read only", "never writes back", "no logins or MFA handed over", "nothing goes out without sign off". Boundaries build trust and limit scope.
- State what is *not* included when it could be assumed (for example "prospecting support is scoped separately").
- No hype, no internal jargon, no hours.

## 4. Pricing math
- Group total = sum of its items. Subtotal = sum of groups.
- HST (Ontario) = 13% of the subtotal, rounded to the cent. Total = subtotal + HST.
- Annual platform: HST is applied per payment option. Options are all at once, twice a year (÷2), quarterly (÷4). Each option shows before tax, HST, with HST.
- Amounts shown as `$00,000.00` CAD.
- *(inferred)* Most buildout item prices are multiples of $225 (for example 4, 5, 6, 7, 8, 10, 12 and 14 units), with a couple of exceptions. This looks like effort estimated in units priced at a flat rate. Confirm the rate and whether it is intentional.
- *(inferred)* The recurring fee is set as a single figure and explained by scope, not built bottom up per item (see `improvements.md`).

## 5. Payment terms (current default)
- Buildout paid 50% when the build begins and 50% at launch. State the dollar amounts with HST included and make the two halves add to the total exactly.
- Annual platform billed from launch; client chooses all at once, twice a year or quarterly.
- Accepted: Interac eTransfer (reference the invoice number), EFT, cheque or bank draft.
- All amounts in Canadian dollars; HST number printed on invoices.

## 6. Numbering and dates
- Invoice number `INV 000009` (six digits, sequential, one per invoice). Project name follows it in the masthead.
- Invoice date is the issue date. The plan carries a "Based on" date: the date of the source material it reflects.

## 7. Consistency checks before sending
1. Counts in intros and panel equal the items.
2. Group totals and subtotal recompute (run `tools/check_totals.py`).
3. HST and each payment option recompute; the two milestone halves sum to the total.
4. Summary panel figures equal the detail below.
5. Plan and invoice list the same deliverables in the same order with the same wording.
6. Names, dates, invoice number, and HST number are right.
7. Nothing in the document contradicts what the client was told (phases, what is included in the recurring fee).
8. PDF opened and read page by page.
