# CALAKAAR Business Brain — Pilot Discovery Guide

**Status:** Interview script for validating a product hypothesis; no customer interviews have been completed.
**Initial hypothesis:** Retail / e-commerce owners need a reliable way to see which products or categories drive revenue, using sales data they can export.

## What this discovery should establish

Learn from recent behavior, not hypothetical enthusiasm:

1. How owners currently answer product/category revenue questions.
2. How often the question comes up and what decision follows.
3. Which data they have, how it is exported, and what makes it hard to use.
4. What evidence and caveats they need before trusting an answer.
5. Whether the problem is important enough to justify a pilot or paid solution.

Do not pitch the full CALAKAAR ecosystem or present the hypothesis as a proven need. Be ready to revise the segment or question if interviews point elsewhere.

## Recruit

The blueprint's initial target is to interview 15 business owners. Aim for owners or operators who make or influence product, inventory, or sales decisions in retail/e-commerce. Record business type and respondent role, but avoid collecting unnecessary personal or confidential details.

Do not treat multiple people from one business as independent businesses. Do not select only people who already like the product.

## Before the session

- Ask permission to take notes; ask separately before recording.
- Explain that this is product research, not a sales commitment.
- Ask the participant not to send customer personal data, payment data, credentials, or confidential exports.
- If demonstrating the current prototype, use the sample or synthetic/redacted data only. The current app has no authentication or business-data isolation and is not ready for sensitive customer files.
- Have the participant describe their actual workflow before showing screens or suggesting answers.

## 25-minute interview script

### 1. Context — 3 minutes

1. “Could you describe your role in the business and the decisions you make about products or sales?”
2. “What kinds of products or categories do you sell?”
3. “What tools or systems do you use to record orders and sales?”

### 2. Recent behavior — 8 minutes

4. “Tell me about the last time you needed to know which products or categories were doing best.”
5. “What prompted you to look?”
6. “Can you walk me through exactly how you found the answer?”
7. “Which report, spreadsheet, or system did you use? What did you have to change or calculate?”
8. “How long did it take, and where did you get stuck?”
9. “What did you do after you had the answer?”
10. “What happens when you cannot get a reliable answer?”

Use neutral follow-ups: “Can you show or describe an example?”, “What happened next?”, “How often has that happened recently?” Avoid “Would an AI dashboard help?” and other leading questions.

### 3. Decision and trust — 5 minutes

11. “What does ‘doing best’ mean for this decision: revenue, units, profit, growth, stock movement, or something else?”
12. “What time period and comparison do you normally need?”
13. “What could make a product ranking misleading?”
14. “What would you need to see to trust an answer from a new tool?”
15. “When would you reject the answer or verify it elsewhere?”

Listen for distinctions such as gross sales versus net sales, discounts/returns, units versus revenue, profit versus revenue, and seasonality. Do not assume revenue is the correct measure just because the demo file has a revenue column.

### 4. Data readiness — 4 minutes

16. “Can your current system export the data you would use for this?”
17. “Which columns are available, and how often can you export them?”
18. “Are product names, variants, returns, discounts, currency, and dates represented consistently?”
19. “What would prevent you from sharing a redacted sample for a private pilot?”

Never request an unredacted file during discovery. If a sample is needed later, agree on a safe transfer and data-handling process first.

### 5. Prototype observation — 3 minutes

Only after the workflow discussion, optionally show the sample-data prototype. Ask the participant to interpret a product/category revenue chart and explain what they would do next.

Observe without coaching:

- Do they understand the metric, period, and labels?
- What evidence do they seek before acting?
- What caveat or comparison is missing?
- What is their first confusion or misinterpretation?

The current sample has 12 rows and fields for order date, product, region, customer ID, units, and revenue. It does not include currency, cost, margin, returns, discounts, inventory, or marketing activity. It can illustrate recorded revenue comparisons, but it cannot support profit claims, stock recommendations, or causal explanations.

### 6. Importance and next step — 2 minutes

20. “How important is improving this workflow compared with other business problems you are working on?”
21. “What do you currently spend—in time, staff effort, or tools—to solve it?”
22. “If we built a small tool around this workflow, what would you need to see to try it?”
23. “Would you be willing to review a prototype or provide a redacted sample later? What would need to be true first?”

Ask about willingness to pay only after understanding the current workflow and impact. Prefer asking how they currently budget for tools that solve similar problems over asking them to endorse a proposed price.

## Evidence capture template

Complete one record per business. Mark interpretation separately from what the participant said or demonstrated.

| Field | Notes |
|---|---|
| Interview ID / date | |
| Business type and respondent role | |
| Recent example of the problem | |
| Current workflow and tools | |
| Frequency / time / workaround | |
| Decision affected and consequence | |
| Definition of “best-performing” | |
| Data fields and export constraints | |
| Trust requirements and failure modes | |
| Current alternatives or spend | |
| Pilot interest and conditions | |
| Exact quote or observed behavior | |
| Researcher interpretation (separate) | |
| Follow-up / unresolved question | |

Use anonymous IDs in research notes. Do not put customer-sensitive source data in the notes or prototype.

## Synthesis and decision

After each interview, record evidence before discussing it as a team. Review patterns across distinct businesses:

- **Problem evidence:** A recent example and an existing workaround are stronger signals than general interest.
- **Frequency and impact:** Note how often the issue occurs and what decision, time, or money is affected; do not convert anecdotes into a quantified market claim.
- **Data feasibility:** Confirm that the fields needed for the chosen metric can be safely exported and interpreted.
- **Trust feasibility:** Identify the evidence and caveats required for owners to act.
- **Commitment evidence:** A scheduled follow-up, redacted sample, or pilot agreement is stronger than “that sounds useful.”

At the end of the planned 15 interviews, choose one of three outcomes:

1. **Continue the hypothesis:** Multiple independent owners describe recent instances, the required data is obtainable, and at least some agree to a concrete next step.
2. **Narrow or change it:** The problem is real but differs by channel, business type, metric, workflow, or data source.
3. **Stop this direction:** The problem is infrequent/low-impact, existing tools solve it adequately, or the data/trust requirements make a focused pilot impractical.

These are qualitative discovery criteria, not statistical proof or a guarantee of willingness to pay. Record the evidence and counterexamples behind the decision, then update the SRS before building the customer-specific workflow.
