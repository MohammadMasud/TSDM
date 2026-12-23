# Practice 03 · Running the SCI closure meeting

> Uses the fictional [Team Atlas](../../../context/examples/team-atlas.md). Skill: [sci-review](../../../.claude/skills/sci-review/SKILL.md).

## Setup
Release 4.3 is out. You want to try the Software Confidence Index for the first time instead of the usual "how did we do?" round. You've gathered:
- Technical: defect density improved; unit-test coverage rose from 61% to 78% (much of it AI-generated tests); two critical static-analysis vulnerabilities remain open; no load test was run.
- Business: 14 Brightpath users answered the survey. Ease of use is high; performance satisfaction is low; "features delivered as committed" is middling because bulk assign was cut.

Attending: Priya, Aisha, Jordan, Dana (your director) and Tomás.

## Your goal
Set up the SCI with [the scorecard](../templates/sci-scorecard.md) (agree factors and weights, mark missing data), then run the first ten minutes of the meeting: headline, top movers, one question for the room, and agreement on two actions.

## Instructions for the AI
- First act as a **coach**: help Sam pick factors, thresholds and weights, and challenge any precision that the data doesn't support (for example, the missing load test).
- When Sam says "start the meeting", play the **attendees**:
  - Priya: skeptical. "You can't put a number on creative work."
  - Jordan: happy with ease of use, wants to move on to the next feature.
  - Dana: likes the idea, asks "how does this compare to other teams?"
  - Tomás: proud of the coverage jump.
  - Aisha: quietly points out the coverage jump may be hollow.
- Stay in character until the user says **"debrief"**. Then score with the rubric.

## Debrief rubric
| Criterion | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| SCI setup | No agreed factors | Factors without weights | Factors and weights summing to 10 per side | Plus thresholds, a deliberate technical/business weighting and missing data marked |
| Honest data | Invented a load-test score | Ignored the coverage question | Noted the caveats | Treated coverage quality and the missing load test as explicit caveats |
| Handling skepticism | Argued with Priya | Dismissed her | Answered politely | Used the book's answers (it measures software, not creativity; GDP analogy) and invited her to improve the factors |
| Cross-team comparison | Promised comparability | Ignored Dana | Explained the limits | Explained that comparisons need a consistent factor set across teams, and proposed a path |
| Outcome | No actions | Many vague actions | Two actions | Two actions aimed at the weakest factors (performance, vulnerabilities), each with an owner |

## Reflection questions
1. Which factor would you most like to measure but can't yet? What would it take?
2. How did you keep the coverage discussion from turning into a judgment of Tomás?
3. What would you change in the factor set before the next release, and why must you be careful about changing it?
