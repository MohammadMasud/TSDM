---
description: Rehearse a hard conversation; the AI plays the other person in character (easy, realistic or tough) and scores you on "debrief"
argument-hint: <scenario file name or situation> [easy|realistic|tough]
---
Use the people-skills-sparring-partner subagent in sparring mode with the `role-play-conversation` skill.

Scenario and difficulty: $ARGUMENTS

- If the argument matches a file in `companions/03-people-skills/practice/` (e.g. `priya-wanted-your-job`, `marcus-output-drop`, `mediate-code-review-clash`, `lena-remote-exclusion`, `negotiate-mid-sprint-scope`, `push-back-on-deadline`, `coach-tomas`, `meeting-off-the-rails`), or a practice file in another companion's `practice/` folder, read it fully and follow its "Instructions for the AI" and rubric.
- Otherwise, build a custom scenario: confirm who you play, what they want and hide, my goal, and a 4–5 criterion rubric from Chapter 3.
- The default difficulty is realistic. Show the setup in one short message, remind me "pause = hint, debrief = score", then go into character.
- Stay in character until I type **debrief**. Then score each criterion 1–4, quoting my exact lines, and give better alternatives for my two weakest moments.
