# How to build invoices and buildout plans

How SentraVoice produces client **buildout plans** (scope of work, no prices) and **invoices** (same scope, priced). This folder is the working record of the logic and context we use today, so we can see what to improve.

| File | What it holds |
|---|---|
| `README.md` | The step-by-step process (this file) |
| `logic.md` | The rules: structure, pricing math, payment terms, writing style, consistency checks |
| `context.md` | What exists today: documents produced, decisions made, where the source material lives |
| `improvements.md` | Change log, open questions and the backlog of improvements |
| `tools/check_totals.py` | Recomputes every total, HST and payment split from a JSON file and flags mismatches |
| `tools/example.json` | Anonymized sample input |

Client look and feel lives in `templates/clients/<client>/` (PACE exists). **Never put a client's real prices, names of their staff or signed documents in this public-facing library; keep them in the client's own files.**

## Process

1. **Gather the source.** Discovery notes, the client's own documents (templates, sample reports, carrier or vendor files), the systems they use, who the users are, and anything they said they will or won't do. Note the date you are basing the plan on.
2. **Name the system.** One sentence: what it does and the single idea that ties the pieces together (for example "built around one set of rules"). This becomes the summary panel note and section intro.
3. **List deliverables.** Each is something the client can see or use, named as a noun ("Pipedrive integration", "Activity log"). Aim for 10 to 25. Split anything a client might want to remove separately.
4. **Group them.** Three to six groups, ordered the way the work flows: foundation and data in, the thing itself, outputs and delivery, oversight, then delivery and verification last. Every plan ends with the same safety group: quality checks, hosting and access, rollout and documentation.
5. **Write each description** following `logic.md` (what the client gets, what it connects to, a concrete example where helpful).
6. **Write the buildout plan.** Use `templates/clients/<client>/buildout-plan.html`. Numbered deliverables, no prices, section 2 is ongoing upkeep.
7. **Price it (invoice only).** Price each deliverable, sum groups, add HST, set payment terms. Run `tools/check_totals.py`.
8. **Build the invoice.** Same deliverables and wording as the plan, in the same order, plus amounts. Use `invoice.html`.
9. **Check.** Counts in the intro match the items, group totals match, every figure in the summary matches the detail, dates and invoice number are right, and plan and invoice agree.
10. **Send, then record.** Add the document to `context.md`, log decisions the client made, and add anything you would do differently to `improvements.md`.

## Rendering to PDF
```
google-chrome --headless --no-pdf-header-footer --print-to-pdf=out.pdf file.html
```
