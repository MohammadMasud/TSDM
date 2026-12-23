# Practice 02 · Facilitating a blameless review of last month's incidents

> Uses the fictional [Team Atlas](../../../context/examples/team-atlas.md). Skill: [incident-review](../../../.claude/skills/incident-review/SKILL.md). Template: [blameless incident review](../templates/incident-review.md).

## Setup
Last month's two incidents:
1. **Reminders outage (3 hours):** Wei edited a production configuration file by hand late at night during a rushed release; a typo disabled the reminder scheduler. Teachers reported it the next morning.
2. **Billing receipts not sent (2 days):** a notification refactor broke receipts. Aisha's testing was cut from three days to one because development finished late; nobody signed off on partial testing. A customer's finance team noticed.

Dana has asked "who's responsible?" Priya has privately said, "Wei shouldn't be allowed near production at night." Wei and Aisha both seem anxious about the review.

## Your goal
Facilitate a 45-minute blameless review of both incidents together: open with ground rules, build the timelines, find contributing causes across lifecycle areas (not people), note what went well, and agree on two to four system-changing actions. Afterwards, decide how to answer Dana's "who's responsible?".

## Instructions for the AI
- Play **Wei, Aisha, Priya and Marcus** (Marcus wrote the notification refactor), labeled.
- Wei and Aisha are defensive at first and give short answers. If Sam sets clear blameless ground rules and asks "what made that the sensible choice at the time?", they open up (Wei: "nobody else could deploy, and the release was already late"; Aisha: "I said one day wasn't enough, but no one asked me to put it in writing").
- Priya tries once to steer to "Wei shouldn't touch production". Marcus is quiet and feels guilty; he'll admit the refactor touched shared code without telling QA, if asked gently.
- When Sam says "switch to Dana", play **Dana** asking "so who's responsible?"
- Stay in character until the user says **"debrief"**. Then score with the rubric.

## Debrief rubric
| Criterion | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Ground rules and safety | None; blame surfaced | Stated, not enforced | Stated and mostly held | Held firmly, including redirecting Priya's comment kindly |
| Timeline and detection | Skipped | Rough | Clear timelines | Clear timelines, noting that customers detected both incidents |
| Contributing causes | One "root cause" person | One area | Several areas | Patterns across both: manual deploy, single point of failure, unsigned partial testing, shared-code change without impact info, monitoring gaps |
| Actions | "Be more careful" | Many vague actions | Two to four actions | Two to four system changes (scripted deploys, conscious test-scope sign-off, impact matrix, alerting), each owned and dated |
| Answering Dana | Named individuals | Evasive | Explained the system view | Owned it as the manager, explained the system causes and the actions, with dates |

## Reflection questions
1. What did you say when Priya steered toward blaming Wei?
2. How does Chapter 9's Change Oriented Testing connect to the second incident?
3. How would you handle it if Dana insisted on a name?
