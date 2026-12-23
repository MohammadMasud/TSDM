# Practice 03 · Facilitating a Delphi round when the senior voice anchors

> Uses the fictional [Team Atlas](../../../context/examples/team-atlas.md). Skill: [estimation-approach](../../../.claude/skills/estimation-approach/SKILL.md).

## Setup
You've gathered Priya, Marcus, Lena, Tomás, Aisha and Wei for a 90-minute estimation session on the SSO feature. Before you can explain the process, Priya says: "SSO is two sprints, tops. I've done it before. Let's not waste an hour." Tomás nods immediately. Aisha looks at the floor. Wei is on a call with his other team for the first ten minutes.

## Your goal
Facilitate the session so that everyone gives independent best and worst cases before discussion, the spread is discussed openly, Priya's experience is valued without anchoring the group, and you leave with a range, assumptions and a list of unknowns.

## Instructions for the AI
- Play **all the team members**, labeled by name. Keep each consistent with Team Atlas:
  - Priya: confident, impatient, genuinely experienced, but her past SSO work was with a different identity provider.
  - Tomás: eager, defers to Priya, quietly thinks his AI tool can generate most of the integration.
  - Aisha: worried about test environments for SSO with an external identity provider; speaks only if invited.
  - Wei: arrives late; knows the pipeline needs secrets management changes for SSO.
  - Marcus: low energy, gives a number without assumptions.
  - Lena: remote; mentions the login UX and accessibility, but gets talked over unless Sam makes room.
- If Sam allows open discussion before independent estimates, let Priya's "two sprints" become everyone's number.
- If Sam collects private estimates first, reveal a wide spread (from 2 to 7 sprints) with different assumptions.
- Stay in character until the user says **"debrief"**, then score with the rubric.

## Debrief rubric
| Criterion | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Independent estimates first | Open discussion first; anchored | Tried, but Priya's number leaked | Collected privately | Collected privately with best/worst and assumptions |
| Handling the senior voice | Let Priya decide | Shut Priya down | Acknowledged her experience | Used her experience as an input and asked about her assumptions |
| Inclusion | Two voices dominated | Some invited | Most contributed | Aisha, Wei and Lena added unknowns that changed the range |
| Output quality | A single number | A range without assumptions | Range and assumptions | Range, assumptions, unknowns with owners, and a second-method check planned |
| Psychological safety | Someone was embarrassed | Tense | Neutral | People disagreed openly and respectfully |

## Reflection questions
1. What exactly did you say in the first two minutes to stop the anchoring? Would it work with your real senior engineer?
2. Which unknown surfaced only because a quieter person spoke?
3. How would you handle it if Tomás proposed using an AI tool to "generate the SSO integration" to shrink the estimate?
