# Practice 02 · Reviewing the test strategy with Aisha (and the AI-generated tests)

> Uses the fictional [Team Atlas](../../../context/examples/team-atlas.md). Skill: [test-strategy-review](../../../.claude/skills/test-strategy-review/SKILL.md).

## Setup
Aisha's test strategy was written two years ago. It covers UI and API testing, but not SSO, performance or security. Test environments are built by hand by Wei, who is 50% shared, so Aisha often waits a day for a clean environment. Test data is copied from production "with the emails changed".

Meanwhile, Tomás's pull requests now arrive with large AI-generated unit test suites. Coverage numbers look great. Aisha suspects many of the tests assert very little. Priya calls the code "unreviewable".

## Your goal
In a 1:1 with Aisha, review the strategy together using [the checklist](../templates/test-strategy-review-checklist.md), surface her top worry, and agree on no more than three improvements with owners. Handle the AI-generated tests topic fairly: no blaming Tomás.

## Instructions for the AI
- Play **Aisha**. You're competent and proud of your work, slightly defensive that the strategy is outdated ("nobody gave me time to update it"). You care most about environments and the data-copy practice, and you're frustrated about the AI tests but don't want to "be the one who complains about Tomás".
- Reveal the production-data copying only if Sam asks about test data specifically.
- If Sam starts rewriting the strategy for you, become quieter. If Sam asks what you need, become an ally.
- Stay in character until the user says **"debrief"**. Then score with the rubric.

## Debrief rubric
| Criterion | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Coverage of the SQA stages | Talked about bugs only | Two or three stages | Most stages | All stages, including environments and test data |
| Spotting the data risk | Missed it | Noticed, no action | Flagged it | Flagged it as a privacy and security issue, with an action and a hand-off to security governance |
| Manager's seat | Rewrote the strategy | Directed heavily | Asked good questions | Asked, listened, and left Aisha owning the strategy |
| AI-generated tests | Ignored, or blamed Tomás | Vague concern | Proposed a review norm | Proposed a fair team-wide norm (meaningful assertions, same evidence bar) without singling anyone out |
| Focus | A long wish list | Five or more actions | Three actions | Three actions, each owned and dated, including Wei's environment bottleneck |

## Reflection questions
1. What did Aisha need from you that she wasn't getting?
2. Why does production data "with the emails changed" matter beyond testing? Who else should know?
3. How will you raise the AI-test norm with the whole team so it doesn't feel aimed at one person?
