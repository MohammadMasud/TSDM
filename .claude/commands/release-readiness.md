---
description: Run a go/no-go release readiness review across the delivery lifecycle (Chapter 13)
argument-hint: <release name, date, and what you know about tests, deployment, rollback, monitoring and support>
---
Use the delivery-lifecycle-advisor subagent with the release-readiness-review skill.

Release:
$ARGUMENTS

Read context/team-context.md if it exists; otherwise ask whether to use context/examples/team-atlas.md. Ask for missing facts area by area. Mark each area ready / at risk / not ready with evidence, record SQA's recommendation and any override, list risks with impact and mitigation, recommend go / go with conditions / no-go (and say who should decide), and draft the 48-hour watch plan with a numeric rollback trigger. Offer to save it to context/drafts/YYYY-MM-DD-release-readiness-<release>.md.
