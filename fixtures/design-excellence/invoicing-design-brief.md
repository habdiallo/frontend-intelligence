# Example — invoicing workflow (illustrative, not researched)
Audience hypothesis: small-business accounts receivable operator. Primary task: identify the next overdue invoice and safely trigger a reminder. Same synthetic dataset and capabilities for both alternatives: invoice ID, client, due date, amount, payment status, reminder action, search and status filter. Success hypothesis: operator finds the correct invoice, identifies amount and due date, sends exactly one reminder or recovers from a network error. Validate with realistic tasks and appropriate users. Existing brand must be supplied, no assumption of green/blue or particular font.

| Axis | Direction A: work queue table | Direction B: list with detail pane |
|---|---|---|
| Structure | row-level comparison and contextual actions | list of invoices, detail context to right/below |
| Strength | amounts/due dates compared easily, efficient repeat | larger contextual detail, fewer columns competing |
| Risk | table width and dense mobile navigation | extra selection step and possible hidden comparison |
| Compact layout | keep key fields and link accessible detail, scroll internally only if necessary | list → detail, preserve filter and selected invoice on return |
| Error | keep filter and selection, explicit retry, avoid duplicate reminder | same behavior |

Choose after knowing task frequency and detail complexity. For a frequent comparison task A is a reasonable hypothesis, not a proven winner. Compare the same dataset and actions, not a visually attractive mock against a weak strawman. Keep typography numeric and legible, hierarchy on overdue work, color plus text for status, semantic tokens from existing brand, and controlled focus/feedback. Avoid decorative KPI panels unless tied to actual decisions. Verify long client names, zero/large amounts, paid/overdue, no results, permission denied, slow network, double submit, keyboard, touch, RTL and native if applicable.
