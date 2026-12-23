---
name: metrics-catalog
description: Build or review a team metrics catalog using Chapter 14 "Metrics based management" (define outcome metrics, correlate them, quantify morale, automate the capture, aggregate with drill-down) and tie every metric to a goal. Use when setting up team metrics, preparing a metrics review for your boss, or when a number is moving and you don't know what it means.
---

# Metrics catalog

## Steps
1. **Start from goals, not tools.** Ask for (or build with `goal-cascade`) the team goals. Every metric must serve one. A metric with no goal is noise.
2. **Define** 4–8 critical outcome metrics. Use the book's examples as a starting set: build failures, build time, reopened bugs, delivery (what the team ships), unit and automated test coverage. Add what the goals demand (e.g., for Team Atlas: change failure rate, production incidents).
   - Reject **surveillance** metrics (breaks, chats, keystrokes, hours online). The book calls these "nonsense".
   - For each metric, write a precise definition (what counts, the unit, the period) to avoid the "reuse" problem of ambiguous words.
3. **Correlate.** For each metric, name the metric it *should* move. The book's example: unit-test coverage up → bugs found in QA down; test automation up → regression time down. If the expected correlation doesn't appear, the practice is missing its purpose; investigate, don't celebrate the number.
4. **Quantify the "unquantifiable".** Morale and engagement: a short pulse survey (2–3 questions, 1–5) and a consistent question in 1:1s, rolled up to the team level only.
5. **Automate.** For each metric, say the source (CI, tracker, incident tool, survey) and whether it's automated. Flag any that cost more than a few minutes a week to collect; the book warns that 20% of your time collecting isn't sustainable (but keep collecting until it's automated).
6. **Aggregate.** Define the levels: application → team → organization. Decide what you look at weekly (aggregated) and when you drill down (thresholds).
7. **Decide the actions.** For each metric: a threshold or trend that triggers a conversation, and what you'd do.
8. **Review with data** (if the user gives numbers): describe the trend, the correlations to check, the 3 questions it raises and the 1 action. Caution about small samples; velocity is for planning, not for comparing people or teams.
9. Offer to save to `context/drafts/YYYY-MM-DD-metrics-catalog.md`.

> 🆕 Beyond the book: the DORA metrics (deployment frequency, lead time for changes, change failure rate, time to restore service) are a widely used outcome set that matches the book's "quantify the outcome" rule. An AI assistant can draft the weekly narrative from aggregated numbers; keep per-person data out of it.

## Questions to ask
- What are the company, division and team goals this quarter?
- What decisions will these metrics help you make?
- Which tools hold the data (CI, tracker, incident management)?
- What are you measuring today, and how long does it take you?
- Who will see these metrics, and could anyone game them?

## Output format
Fill `companions/14-art-of-management/templates/metrics-catalog.md`:
| Metric | Goal it serves | Definition | Source | Automated? | Aggregation | Expected correlation | Trigger → action |
Then a "This week" box: the trend summary, 3 questions, 1 action.

## Quality check
- [ ] Every metric maps to a goal.
- [ ] No surveillance or individual-ranking metrics.
- [ ] Each metric has a precise definition and an expected correlation.
- [ ] Morale is measured at the team level, via pulse checks or 1:1s.
- [ ] The automation status is clear; manual collection is time-boxed.
- [ ] Aggregation levels and drill-down thresholds are defined.
