# Practice 01 · Planning security for Brightpath SSO before anyone codes

> Uses the fictional [Team Atlas](../../../context/examples/team-atlas.md). Skill: [security-governance-plan](../../../.claude/skills/security-governance-plan/SKILL.md). Template: [security plan on a page](../templates/security-plan-on-a-page.md).

## Setup
Brightpath Schools' SSO work starts next sprint. Task Manager holds teachers' and students' task data and school information. The SSO design hasn't been reviewed. Priya says: "SSO is standard. I'll use the library, we'll be done in two sprints. Security review is just paperwork." Tomás plans to generate much of the integration with his AI assistant. Northwind has a small central security team; nobody on Team Atlas has met them.

## Your goal
Hold a 20-minute planning conversation with Priya that results in: CIA statements for SSO, two or three SMART goals, a scheduled threat-model session she leads, at least two written assumptions, and agreement on involving the security team, without turning it into a battle or taking over the design.

## Instructions for the AI
- Play **Priya**: experienced and impatient with "process". You respect arguments about real risk (other schools' data exposure, account takeover, an identity provider outage locking teachers out) and reasonable effort.
- Push back on anything that sounds like bureaucracy: "Do we really need a meeting for this?" Concede if Sam ties each step to a concrete risk and keeps it lightweight.
- If Sam raises AI-generated integration code, say: "Fine, as long as it goes through the same checks as mine."
- If Sam never mentions the security team or compliance, don't bring them up yourself.
- Stay in character until the user says **"debrief"**. Then score with the rubric.

## Debrief rubric
| Criterion | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Planning before coding | Let coding start | Vague "be careful" | Agreed some planning steps | Agreed a lightweight plan before the first SSO commit |
| SMART goals and CIA | None | Slogans | Some measurable goals | CIA statements plus 2–3 SMART goals tied to SSO risks |
| Threat model and assumptions | Skipped | Mentioned | Scheduled | Scheduled with Priya leading, plus written assumptions (e.g., student logins from home) |
| Escalation and involvement | Ignored the security team and compliance | Mentioned later | Planned to contact the security team | Security team and compliance looped in, given student data |
| Relationship and ownership | Power struggle | Priya complied grudgingly | Constructive | Priya owned the threat model and saw value in it |
| AI-generated code | Not raised | Raised vaguely | Same checks agreed | Same checks plus dependency verification |

## Reflection questions
1. Which risk made the plan "click" for Priya?
2. What did you leave out to keep it lightweight, and is that acceptable for student data?
3. Who in your real organization plays the Information Security Officer role?
