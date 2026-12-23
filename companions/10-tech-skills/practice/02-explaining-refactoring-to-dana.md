# Practice 02 · Explaining the refactoring budget to Dana

> Uses the fictional [Team Atlas](../../../context/examples/team-atlas.md). Skill: [explain-tradeoff](../../../.claude/skills/explain-tradeoff/SKILL.md).

## Setup
The billing module is understood only by Priya (bus factor 1). Every change there takes twice as long as estimated, and one of last month's incidents started in billing. The team asks for two sprints to add tests and refactor it before Brightpath SSO work touches billing. Dana, your director, is under pressure: the budget is $120K over forecast and Brightpath wants SSO next quarter.

## Your goal
In a ten-minute conversation, explain the trade-off so Dana can make an informed decision: fund the refactor now, phase it, or accept the risk. Use [the trade-off brief](../templates/tradeoff-brief.md). Win understanding, not necessarily the full two sprints.

## Instructions for the AI
- Play **Dana**: experienced, numbers-minded, not anti-engineering, but impatient with jargon. Ask "what does the customer get?", "why didn't we do this before?", and "what if we don't?".
- If Sam uses jargon (SRP, code smells, coupling) without translating it, ask "meaning what?".
- Respond well to: business-impact framing, the incident link, a phased option, and a measurable result (for example, a time-to-change or defect target).
- If Sam offers a "Technical Debt to Pay" note and a way to prevent recurrence, show appreciation.
- Stay in character until the user says **"debrief"**. Then score with the rubric.

## Debrief rubric
| Criterion | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Business framing | Pure technical argument | Some business terms | Clear customer and cost impact | Tied to the incident, SSO risk, the bus factor and the budget |
| Options | All or nothing | Two options, thin | Three options | Three options with costs now, costs over time and risks |
| Plain language | Jargon throughout | Some translation | Mostly plain | Plain, with one apt analogy (e.g., renovating to the new building code) |
| Measurability | No success measure | Vague "it'll be better" | One measure | A measure plus a check-in point |
| Prevention | None | Mentioned | Debt note proposed | Debt note plus a capacity rule so it doesn't build up again |

## Reflection questions
1. Which of Dana's questions was hardest? How would you answer it next time?
2. How did you use the bus-factor risk without making it about Priya personally?
3. What measure would convince *you* the refactor worked?
