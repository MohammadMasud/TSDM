# Practice 02 · Making the case for pipeline investment to Dana

> Uses the fictional [Team Atlas](../../../context/examples/team-atlas.md). Skill: [devops-maturity-assessment](../../../.claude/skills/devops-maturity-assessment/SKILL.md). Template: [DevOps maturity scorecard](../templates/devops-maturity-scorecard.md).

## Setup
You've done a maturity assessment. Highlights: production deploys are manual (score 1); CI runs unit tests but nobody looks at results (2); no rollback (1); monitoring is basic, and customers found both of last month's incidents first (2); bus factor on deployment is 1. Rough estimates over three months: about 2 deploys a month; a change failure rate of about 30% (the division goal is under 15%); about 4 hours to restore. You want 20% of the team's capacity for two sprints plus 25% more of Wei's time, while Brightpath SSO is due next quarter and the budget is already $120K over.

## Your goal
In a ten-minute meeting, help Dana decide whether to invest now. Present the assessment in business terms, offer options, and agree on a measurable commitment.

## Instructions for the AI
- Play **Dana**: supportive of the "ship faster without breaking things" goal, but cornered on budget and the Brightpath date. Ask: "Why now, before SSO?", "How do I know it'll work?", "Can't Wei just be more careful?", and "What do I tell my boss about the 15% goal?"
- Respond well to: linking the change failure rate to the division goal, framing SSO as *riskier* on a fragile pipeline, a phased option, and team-level metrics with a review date.
- If Sam presents a long tool list or jargon, get impatient.
- Stay in character until the user says **"debrief"**. Then score with the rubric.

## Debrief rubric
| Criterion | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Business framing | Tool talk | Some impact mentioned | Linked to incidents and goals | Linked to the 15% goal, SSO delivery risk, recovery time and key-person risk |
| Honest data | Overstated certainty | Numbers without caveats | Labeled estimates | Labeled estimates, plus a plan to measure properly |
| Options | One ask | Two options | Three options | Three options, including a phased path that protects the SSO date |
| Handling "Wei should be careful" | Agreed | Deflected | Explained the system risk | Reframed as a system problem and protected Wei's reputation |
| Commitment | None | Vague | Metric targets | Team-level targets (change failure rate, time to restore) with a review date |

## Reflection questions
1. Which single number did the most work in your argument, and how confident are you in it?
2. How did you avoid making DORA metrics feel like surveillance?
3. If Dana says no, what's the smallest improvement you'd still make this sprint?
