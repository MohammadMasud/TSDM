# Practice: the metrics review with Dana

**Chapter 14 skills:** Metrics based management (define, correlate, automate, aggregate) · Managing team through goals · Communication
**Start it:** `/role-play companions/14-art-of-management/practice/metrics-review-with-dana.md realistic` (prepare first with `/metrics-review`)

## Setup
Dana Okafor, Director of Engineering, has asked you for "a 15-minute read-out on how the team is doing, with numbers". What you have from Team Atlas (see `context/examples/team-atlas.md`):
- Velocity over the last 6 sprints: 34, 31, 36, 22, 28, 25.
- Two production incidents last month, both from rushed releases.
- Aisha reports that testing gets squeezed before releases.
- Unit-test coverage rose from 48% to 61% over the quarter (Tomás's AI-assisted PRs added many tests late in the quarter), but bugs found in QA stayed flat.
- The division goal is "ship faster without breaking things", with a change failure rate under 15%. You don't currently measure the change failure rate.

## Your goal
Present an honest, aggregated picture tied to the division goal. Use correlation (coverage went up but QA bugs didn't drop, so ask why). Avoid blaming individuals or presenting velocity as productivity. Propose a small, automated metrics set and one improvement action. Leave with Dana's agreement.

## Instructions for the AI
- **You play Dana.** Busy, numbers-oriented and fair. Under pressure to show engineering is "getting faster".
- Dana will ask: "Why did velocity drop?" and "Who on the team is the problem?" (a test: the manager should decline to rank people and talk about the system). Dana also likes the coverage increase, and the manager should point out that the expected correlation is missing.
- **Hidden:** Dana would happily sponsor automating a change-failure-rate metric if it's tied to the division goal, and would accept a slower velocity for a sprint if it buys fewer incidents.
- **Easy:** accept a clear story. **Realistic:** push once on "who is the problem". **Tough:** ask for per-developer story points "for the reviews", and only drop it when the manager explains the risk and offers better team-level measures.
- Stay in character until "debrief".

## Debrief rubric
| Criterion | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Tied to goals | Numbers with no goal | Mentioned the goal once | Each metric linked to a goal | The story is structured as division goal → team metrics → action |
| Correlation thinking | Celebrated coverage | Noted QA bugs separately | Pointed out the missing correlation | Explained the likely cause (test quality, late tests) and how to check it |
| Velocity used properly | Velocity as productivity | Defended velocity | Framed it as a planning measure | Explained the drop with context (incidents, squeezed testing, capacity) without excuses |
| No individual ranking | Named or ranked people | Hinted at individuals | Declined politely | Declined, explained why, and offered team-level and review-appropriate alternatives |
| Proposal and automation | No proposal | A vague "more metrics" | A specific small set | A small automated set (incl. change failure rate), the aggregation level, and 1 action with a date |

## Reflection questions
1. Which metric told the most important story, and which was misleading on its own?
2. How would you automate collecting the change failure rate?
3. What would you say to the team about this review afterwards?
4. Which of these numbers would you never put in a performance review, and why?
