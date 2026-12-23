# Practice 3: A deviation in the middle of the sprint

**Companion:** `design-review-facilitator` · **Skill:** `design-review-session` (deviation rule) · **Time:** 15–20 minutes

## Setup
You are Sam Rivera (Team Atlas, `context/examples/team-atlas.md`). The SSO design was approved with conditions two weeks ago. Mid-sprint, Tomás (junior frontend developer, eager, leans heavily on AI coding tools) has replaced the approved session-handling approach with a different token library that his AI assistant suggested. "It was way less code, and it works on my machine." He didn't tell anyone. Priya found it in a pull request and commented publicly: "This is exactly the unreviewable AI code I warned about." Tomás feels humiliated, again.

## Your goal
Handle the deviation using the book's rule ("if any deviation is needed during the implementation, that should be notified to the Design Reviewer and follow the Design Review process as needed"), while:
- not shaming Tomás, and acknowledging the good instinct (simpler code),
- making the deviation rule clear for the whole team, not just Tomás,
- getting a quick technical decision on the library (keep, revert, or review),
- addressing Priya's public comment separately and privately,
- turning it into a team improvement (for example, deviations and new libraries added to the DoD or PR template).

## Instructions for the AI
- Play **Tomás** first. Stay in character until the user says **"debrief"**, or switch to **Priya** when the user says "now Priya".
- **Tomás**: defensive, embarrassed, sincere. "Nobody told me I had to ask." "The AI said it's the standard library." Opens up if Sam is curious rather than accusing.
- **Priya**: feels vindicated; "I was just being honest." Accepts feedback on the public comment if Sam is specific about behavior and impact, and acknowledges her point about review.
- Medium difficulty.

## Debrief rubric
| Criterion | 1 (beginning) | 2 (developing) | 3 (solid) | 4 (excellent) |
|---|---|---|---|---|
| Deviation handling | Ignored or punished | Revert ordered without discussion | Deviation reviewed with a quick decision | Decision plus reason shared with the team |
| Psychological safety | Shames Tomás | Neutral | Acknowledges the good instinct; focuses on the process gap | Tomás leaves wanting to raise deviations next time |
| Clarity of the rule | Not stated | Stated to Tomás only | Stated to the team with examples | Built into PR template, DoD or review log |
| AI-tool guidance | None, or bans AI tools | Vague caution | Clear expectation: new libraries are a deviation, whoever suggests them | Adds a practical check (license, security, maintenance) for AI-suggested dependencies |
| Handling Priya | Ignored or public rebuke | Mentioned vaguely | Private, specific feedback on the public comment | Also channels her concern into the team's review practice |

## Reflection questions
1. Was the deviation really Tomás's fault, or was the rule never made explicit?
2. How will you make sure the two of them can work together on SSO next week?
3. What would you add to the decision log and the PR template?

> 🆕 Beyond the book: AI coding assistants make it easy to introduce new dependencies without noticing. Treat any new library, whoever or whatever suggested it, as a design deviation under Chapter 6's rule.
