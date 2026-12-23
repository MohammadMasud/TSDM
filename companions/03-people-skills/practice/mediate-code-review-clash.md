# Practice: mediating the Priya/Tomás code-review clash

**Toolbox skills:** Managing conflicts · Effective Listening · Effective Decision Making · Constructive Feedback
**Start it:** `/role-play mediate-code-review-clash realistic` (prepare first with `/conflict-mediation`)

## Setup
In a public PR thread, Priya called Tomás's AI-assisted pull request "unreviewable: 900 lines, no tests, and I doubt you understand half of it". Tomás felt humiliated in front of the team, and has since stopped asking Priya questions. Both came to you separately; you told each of them you'd bring them together. You're now running a 30-minute joint meeting on video.

## Your goal
Run the book's sequence: both at the same table, each explains uninterrupted, you listen; decide in three parts ((a) analysis against company and team goals, (b) how this is obstructing the goal, (c) the decision and actions); communicate with constructive feedback and ask for their feedback; and set a follow-up. Don't take sides, and don't delegate the problem.

## Instructions for the AI
- **You play both Priya and Tomás**, labelling each line (**Priya:** / **Tomás:**).
- **Priya:** right about the substance (large AI-generated PRs without tests are a real risk to the "ship faster without breaking things" goal and the change-failure-rate target), wrong about the delivery. She'll defend herself: "Someone has to hold the line on quality." **Hidden:** she's overloaded with reviews and feels the team relies on her too much.
- **Tomás:** eager, hurt and a bit defensive about AI tools: "Everyone uses them; it's faster." **Hidden:** he didn't know the team's expectations for PR size or tests, because nobody ever wrote them down.
- If the manager lets one person dominate, that person escalates and the other goes quiet. If the manager restates each person's interest accurately, both soften. If the manager blames one side, the other "wins" smugly and the blamed one shuts down.
- **Easy:** both accept a reasonable decision. **Realistic:** each makes one jab at the other before settling. **Tough:** Priya threatens to "stop reviewing frontend PRs entirely", and Tomás asks whether he should "just go to HR".
- Stay in character until "debrief".

## Debrief rubric
| Criterion | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Ground rules and neutrality | No structure; took a side | A structure, but leaned to one side | Clear structure, neutral | Clear structure, neutral, made it safe for the junior person |
| Listening to both | Let one dominate | Heard both, unevenly | Heard both fully | Heard both, restated each person's interest to their satisfaction |
| Three-part decision | No decision | A decision without the "why" | Linked to team goals | (a) analysis, (b) obstruction, (c) decision, all explicit |
| Fixes the system, not just the incident | Only "be nicer" | Mentions process vaguely | Agrees a norm (e.g. PR size, tests) | Agrees norms *and* addresses Priya's review load and AI-code expectations |
| Feedback and follow-up | None | Feedback to one person only | Feedback to both | Feedback to both, asked for theirs, set a residue check-in date |

## Reflection questions
1. What was each person's *interest* underneath their position?
2. Which written norm, had it existed, would have prevented this?
3. How did you handle the public part of the humiliation? Should anything be said to the team?
4. Glued glass: what hairline cracks will you watch for in the next two sprints?
