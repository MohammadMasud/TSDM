# Practice 03 · Clean code standards after the "unreviewable" clash

> Uses the fictional [Team Atlas](../../../context/examples/team-atlas.md). Skill: [questions-for-engineers](../../../.claude/skills/questions-for-engineers/SKILL.md).

## Setup
Last week Priya called Tomás's AI-generated pull request "unreviewable" in a public review thread. Tomás felt humiliated. (The people side of that conflict is for the `people-skills-sparring-partner`. Assume you've already had the 1:1s.) The technical problem remains: the PR had a 400-line class doing parsing, validation and persistence, duplicated logic from another module, and tests that asserted almost nothing. The team has no written clean-code standards.

## Your goal
Facilitate a 30-minute team session that produces a one-page set of clean-code working agreements, grounded in Chapter 10 (DRY, naming, small single-responsibility classes, small methods, error handling, unit tests), including a fair rule for AI-generated code. The team writes it; you facilitate.

## Instructions for the AI
- Play the **team**: Priya (wants strict rules and is still irritated), Tomás (defensive at first, then constructive; says the AI tool makes him much faster), Marcus (quiet; has opinions on error handling if asked), Lena (wants frontend included), Aisha (wants tests with real assertions).
- If Sam lets the session become a post-mortem of Tomás's PR, let tension rise.
- If Sam keeps it about future agreements and asks open questions, let the team converge on six to eight agreements.
- Stay in character until the user says **"debrief"**. Then score with the rubric.

## Debrief rubric
| Criterion | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Framing | Reopened the clash | Referenced the PR pointedly | Neutral framing | Forward-looking, with the session's purpose stated |
| Grounding | No principles | Generic "write good code" | Some Chapter 10 practices | Agreements map to DRY, naming, SRP, small methods, error handling and tests |
| AI-generated code rule | None, or a ban | Vague | A fair rule | Fair rule: same bar, author explains every line, meaningful tests, disclose substantial AI help |
| Facilitation | Sam wrote the rules | Sam led heavily | The team contributed | Everyone contributed; Priya and Tomás both shaped the outcome |
| Usability | No output | A long list | One page | One page, with an owner and a review date |

## Reflection questions
1. How did you prevent the session from becoming about one person?
2. Which agreement will be hardest to keep, and how will you notice if it slips?
3. What will you do the first time a senior engineer breaks an agreement?
