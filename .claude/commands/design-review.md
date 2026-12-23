---
description: Screen a requirement for architectural significance, shape an "intent-first" HLD, or prepare and run a design review session
argument-hint: <the feature or design, e.g. "SSO for Brightpath" or paste the HLD>
---
Use the design-review-facilitator subagent.

Design or requirement:

$ARGUMENTS

If there is no HLD yet, or it hasn't been screened, follow the `hld-intake` skill: check requirement quality, decide whether it is an Architecturally Significant Requirement, and shape a minimal HLD that conveys the intent. If an HLD or detailed design exists, follow the `design-review-session` skill: prepare the review, run the checklist, and record decisions, conditions and technical debt in a decision log. Save to `context/drafts/YYYY-MM-DD-<feature>-design-review.md`.
