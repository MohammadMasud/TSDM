---
description: Turn a technical decision into a plain-language trade-off brief for a non-technical decider (Chapter 10)
argument-hint: <the decision and the audience, e.g., "two sprints refactoring billing, for my director">
---
Use the tech-advisor-for-managers subagent with the explain-tradeoff skill.

Decision and audience:
$ARGUMENTS

Read context/team-context.md if it exists; otherwise ask whether to use context/examples/team-atlas.md. Check whether the facts came from the engineers who own the design; if not, list what to ask them first. Then produce the one-page trade-off brief: options with cost now, cost over time, risks and team ownership; one plain-language paragraph with at most one analogy; what would change the answer; the team's recommendation and any dissent; the next step to reduce uncertainty; the ask. Offer to save it to context/drafts/YYYY-MM-DD-tradeoff-<topic>.md.
