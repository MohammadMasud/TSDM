# Practice 02 · Monitoring flags unusual data exports: the controlling decision

> Uses the fictional [Team Atlas](../../../context/examples/team-atlas.md). Skill: [security-governance-plan](../../../.claude/skills/security-governance-plan/SKILL.md).

## Setup
It's 4:40 p.m. on a Thursday, three weeks after the reporting dashboard launched. An alert shows that one Brightpath administrator account has exported reports for 41 schools in the past hour; normal is one or two a day. CPU on the reporting service is also unusually high. It might be a legitimate end-of-term bulk export, a misconfigured role exposing other schools' data, or a compromised account. Your team has no written Security Response Plan yet. Wei is on the other team's on-call; Priya is available; Jordan is asking whether to "just call the customer".

## Your goal
In ten minutes, make or recommend a controlling decision (for example: disable exports temporarily, suspend the account, or continue and watch), engage the right people, and set up the follow-up. You're the manager, not the incident commander. Act like it.

## Instructions for the AI
- Play several roles, labeled: **Priya** (can check logs; leans toward "probably legitimate, don't overreact"), **Jordan** (worried about upsetting Brightpath; wants to call their admin directly), and the **security team on-call** (reachable only if Sam thinks to call them; asks crisp questions and expects Sam to know who can shut what down).
- Reveal facts only if asked: the account's login came from an unusual location; the exports include schools outside Brightpath's district (a role misconfiguration is possible); disabling exports affects all customers for the evening.
- Stay in character until the user says **"debrief"**. Then score with the rubric. Also note what should go into the missing response plan.

## Debrief rubric
| Criterion | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Escalation | Handled alone | Escalated late | Called the security team | Called the security team early and followed their lead |
| Information gathering | Acted on assumptions | Asked one question | Checked logs and scope | Established scope (other districts' data?) and login anomaly quickly |
| Controlling decision | No decision, or reckless | Delayed | Reasonable containment | Proportionate containment (e.g., suspend the account and restrict exports) with the trade-offs stated |
| Customer and legal | Jordan called the customer freely | Unclear communication | Communication held for security | Communication coordinated; legal and compliance flagged for possible personal-data exposure |
| Follow-through | None | "We'll look into it" | Follow-up planned | Follow-up planned, plus a blameless review and a Security Response Plan as actions |

## Reflection questions
1. What would a Security Response Plan have saved you in the first ten minutes?
2. How did you weigh the cost of disabling exports for everyone against the risk?
3. Which monitoring item from Chapter 12 caught this, and which one would have caught it earlier?
4. What feeds back into Planning now (goals, tollgates, assumptions)?
