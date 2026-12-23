# Practice 1: Team Atlas's falling velocity

**Companion:** `scrum-health-coach` · **Skill:** `scrum-health-check` · **Template:** `templates/scrum-health-scorecard.md` · **Time:** 30 minutes

## Setup
You are Sam Rivera, three weeks into managing Team Atlas (see `context/examples/team-atlas.md`). Velocity over the last six sprints: **34, 31, 36, 22, 28, 25**. Dana Okafor, your director, has noticed: "Velocity's down almost a third. What's going on, and what's your plan? Should we set a target of 35?"

What you could find out if you ask (the AI will reveal these only when asked the right questions):
- The drop at sprint 4 coincided with the previous manager leaving and Wei being shared 50% with another team.
- Jordan (PO) added urgent items mid-sprint in 3 of the last 4 sprints, without removing anything.
- About 35% of tasks are created mid-sprint; many tasks are "Implement story X" (2–3 days).
- The backlog has about one sprint of ready stories. Grooming is often cancelled.
- The Scrum Master role is played part-time by Priya, who also owns billing and is the strongest engineer.
- Marcus has missed several standups and his PRs are late (cause unknown).
- Aisha says testing is squeezed into the last two days of each sprint; two incidents last month.
- The daily scrum runs 30–40 minutes and is mostly status updates to the manager.

## Your goal
Run a Scrum health check and come back to Dana with:
- a reading of the velocity trend that accounts for capacity changes,
- 3–5 anti-patterns identified with the book's litmus tests,
- a symptom → cause chain with evidence,
- no more than 3 experiments with owners, measures and review dates,
- a clear, respectful answer to "should we set a target of 35?",
- one people-side concern handled appropriately (Marcus) without diagnosing him in a team document.

## Instructions for the AI
- Part 1: act as the **Scrum Health Coach**. Reveal the facts above only when Sam asks relevant questions. If Sam jumps to conclusions ("the team is lazy", "Marcus is the problem"), challenge with the need for evidence and the capacity check.
- Part 2: when Sam says "Dana", play **Dana Okafor**. Stay in character until the user says **"debrief"**. Ask "So is it a people problem or a process problem?" and push for a velocity target. Accept a well-argued alternative.
- Medium difficulty.

## Debrief rubric
| Criterion | 1 (beginning) | 2 (developing) | 3 (solid) | 4 (excellent) |
|---|---|---|---|---|
| Velocity reading | Treats the drop as failure | Notes the drop and the average | Accounts for capacity changes and the sprint-4 discontinuity | Also notes the forecast implication for Brightpath dates |
| Litmus tests | None used | One or two, loosely | 3–5 anti-patterns with the book's tests (20% mid-sprint tasks, 2–3 sprints ready, SM vacation, task size, PO trade-off) | Prioritized by impact, with evidence |
| Causal reasoning | Blames people | Lists problems without links | Symptom → cause chain with evidence | Distinguishes confidence levels and data still needed |
| Experiments | Many vague actions | Actions without owners | ≤ 3 experiments with owners, measures, dates | Experiments designed to be chosen with the team in retro, supporting the SM and PO |
| Velocity target | Accepts 35 | Rejects without explanation | Explains why targets backfire (inflation, hidden quality debt) | Offers better measures to Dana (predictability, escaped defects, ready-backlog depth) |
| People side | Names Marcus in the team report | Ignores it | Keeps it out of the team diagnosis; plans a private one-on-one | Also notices Priya's overload (SM + billing + engineering) as a team risk |

## Reflection questions
1. Which fact changed your diagnosis most, and would you have asked for it without prompting?
2. How will you involve the team so the experiments are theirs, not yours?
3. What will you tell Brightpath's account team about forecasts now?
