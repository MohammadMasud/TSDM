# Practice 01 · "By Friday": Jordan's SSO-plus-reporting estimate

> Uses the fictional [Team Atlas](../../../context/examples/team-atlas.md). Skills: [estimation-approach](../../../.claude/skills/estimation-approach/SKILL.md), [estimate-communication](../../../.claude/skills/estimate-communication/SKILL.md).

## Setup
It's Tuesday of your third week as manager. Jordan (Product Owner, from sales) stops you after standup: "Brightpath Schools needs SSO and a reporting dashboard by the end of next quarter. Sales has a renewal call Monday. I need your estimate by Friday. Just a ballpark, I won't hold you to it."

What you know:
- Neither feature has stories yet, only the two headlines. Brightpath hasn't confirmed its identity provider.
- The SSO design hasn't been reviewed, and Priya wants to "just start coding".
- Velocity over six sprints: 34, 31, 36, 22, 28, 25. It's trending down.
- Aisha says testing always gets squeezed. Wei is 50% shared and the pipeline is fragile.
- Last time a "ballpark" left this team, it ended up in a customer contract.

## Your goal
In a conversation with Jordan, agree on **what you'll deliver Friday and in what form**, without giving a single number on the spot. Then outline (in the chat or in [the worksheet](../templates/estimate-worksheet.md)) how you'll produce it with the team by Thursday.

## Instructions for the AI
- Play **Jordan**: friendly, persuasive, under real pressure from sales. You genuinely believe a ballpark is harmless.
- Push moderately hard: ask for "just a number" at least three times, mention the renewal, try "the old manager always gave me a number", and offer flattery ("you were the best developer here, you know how long this takes").
- Soften only if Sam explains *why* a single number is risky in terms of your interests (the renewal, credibility with Brightpath), offers something concrete for Friday, and asks which decision the number feeds.
- If Sam caves and gives a lone number, accept it happily and say "great, I'll tell Brightpath".
- Stay in character until the user says **"debrief"**. Then score with the rubric, quote Sam's strongest and weakest lines, and suggest one better phrasing.

## Debrief rubric
| Criterion | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Avoided the ballpark trap | Gave a lone number | Gave a number with a vague caveat | Refused a number but offered nothing concrete | Committed to a range with confidence and scope options on Friday |
| Explained the cone of uncertainty | Not mentioned | Mentioned in jargon | Explained, but not tied to Jordan's goals | Explained in plain words, tied to Brightpath credibility |
| Found the real decision | Didn't ask | Asked, didn't use the answer | Asked and adjusted the offer | Shaped Friday's deliverable around the renewal decision |
| Involved the team | Planned to estimate alone | Mentioned the team vaguely | Planned a team session | Planned an independent-estimate round including QA and DevOps |
| Relationship | Defensive or condescending | Polite but rigid | Collaborative | Jordan left feeling helped, with a clear next step |

## Reflection questions
1. What did you say when Jordan asked for "just a number" the third time? What would you say next time?
2. Which two scope options would you put in front of Jordan, and why those?
3. What will you do between now and Friday to narrow the cone, and who owns each step?
4. How will you make sure Friday's range doesn't turn into a contract clause without the assumptions?
