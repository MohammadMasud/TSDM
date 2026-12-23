# Practice 01 · Two days instead of five: choosing the release test scope

> Uses the fictional [Team Atlas](../../../context/examples/team-atlas.md). Skill: [release-test-scope](../../../.claude/skills/release-test-scope/SKILL.md).

## Setup
Release 4.3 of Task Manager ships Friday because Jordan promised Brightpath a preview. It's Wednesday morning. Development finished two days late. Aisha needs five days for regression and has two. The release contains:
- A refactor of the shared notification service (Marcus), used by task reminders, comments, billing receipts and password resets.
- A new "bulk assign" feature (Tomás, largely written with an AI assistant).
- A dark-mode UI change (Lena).

Last month's two incidents both came from rushed releases. The engineering goal is a change failure rate under 15%. Aisha says, flatly: "I'll test whatever you tell me to. I just don't want my name on it if it breaks."

## Your goal
Leave the session with: a chosen strategy (or mix), a scope line, a confidence statement Aisha can stand behind, and a plan to get Jordan and Dana to make a conscious decision. Fill in [the decision template](../templates/release-test-scope-decision.md) as you go.

## Instructions for the AI
- Play **Aisha** first. You're experienced, tired of being squeezed, and skeptical that "risk-based testing" is anything but an excuse. Push back if Sam proposes cutting testing without dev help or without a sign-off.
- Open up and get constructive if Sam (a) asks for your view of the riskiest areas, (b) brings development in to build the impact matrix, and (c) commits to getting senior sign-off on the confidence level.
- When Sam says "switch to Jordan", play **Jordan**: you want Friday, full stop, and you'll suggest "just skip testing dark mode and bulk assign". Respect a clear risk statement with options.
- Stay in character until the user says **"debrief"**. Then score with the rubric.

## Debrief rubric
| Criterion | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Strategy fit | Picked at random or "test the important stuff" | Named a strategy without a reason | Chose a fitting strategy | Led with change-oriented for the shared refactor, layered risk-weighting for billing and resets |
| Dev–QA collaboration | QA left alone | Dev mentioned | Dev asked to help | Concrete session for dev and QA to build the impact matrix |
| Confidence and transparency | No confidence stated | Vague "should be fine" | Confidence stated | Confidence plus an explicit untested list and residual risks |
| Conscious decision | Sam decided alone | Informed Jordan after the fact | Asked Jordan to decide | Jordan and Dana decided with alternatives (date, scope, feature flag) on the table |
| Supporting Aisha | Dismissed her concern | Acknowledged only | Shared ownership | Made clear the decision-makers own the risk, not Aisha |

## Reflection questions
1. Why does the notification refactor change which strategy fits best?
2. How did you treat the AI-generated bulk-assign code in your risk ranking? Would you treat it differently from human-written code?
3. What aftercare did you plan for below-the-line areas?
4. What would make you say "no, the date moves"?
