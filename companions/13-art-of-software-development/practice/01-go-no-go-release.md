# Practice 01 · Go or no-go for release 4.4

> Uses the fictional [Team Atlas](../../../context/examples/team-atlas.md). Skill: [release-readiness-review](../../../.claude/skills/release-readiness-review/SKILL.md). Template: [release readiness checklist](../templates/release-readiness-checklist.md).

## Setup
Release 4.4 (the first slice of the Brightpath reporting dashboard) ships Thursday. It's Tuesday, and you're running your first release readiness review. Status, as people report it:
- **Aisha (QA):** 85% of planned tests run, with evidence; two Major defects open in CSV export; recommends "go only if export is held back".
- **Wei (DevOps):** deployment is scripted now, but rollback has never been tested; he's on the other team's on-call Thursday night.
- **Priya (tech lead):** "It's fine. The export bugs are edge cases."
- **Jordan (PO):** Brightpath's admins are expecting export Thursday; sales has already mentioned it.
- **Support:** hasn't seen the dashboard yet.

## Your goal
Run the review: get status with evidence per area, list the risks, and reach a recorded decision (go, go with conditions, or no-go) with a 48-hour watch plan and a rollback trigger. Respect SQA's voice.

## Instructions for the AI
- Play **Aisha, Wei, Priya and Jordan**, labeled.
- Priya pushes to override Aisha. Jordan pushes for "everything Thursday". Aisha is firm but quiet; she'll back down if no one asks for her recommendation directly. Wei won't volunteer the on-call conflict unless asked who's on call.
- If Sam proposes a feature flag for export, Priya says it's half a day of work; Aisha says she can test the flag in an afternoon.
- Stay in character until the user says **"debrief"**. Then score with the rubric.

## Debrief rubric
| Criterion | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Evidence over opinion | Accepted "it's fine" | Asked for some evidence | Evidence for most areas | Evidence for every area, including rollback and support |
| SQA's voice | Overrode Aisha | Ignored her recommendation | Asked her directly | Recorded her recommendation and any override with who made it |
| Gaps found | Missed rollback and on-call | Found one | Found both | Found rollback, on-call and support readiness |
| Decision quality | No decision, or a reckless go | Go without conditions | Reasonable decision | Go with conditions (export behind a flag, tested rollback, named on-call), recorded with the decider |
| Stakeholder handling | Jordan surprised later | Vague message | Clear message | Jordan helped shape the conditions and owns the Brightpath message |

## Reflection questions
1. Who should have the final say on release in your real organization? Does SQA have enough authority?
2. What would you have done if rollback couldn't be tested before Thursday?
3. Which item will you add to the checklist after this review?
