---
description: Build a security governance plan per phase (Planning, Execution, Monitoring, Controlling) and a review cadence (Chapter 12)
argument-hint: <product or feature, its sensitive assets, and who uses it>
---
Use the security-governance-advisor subagent with the security-governance-plan skill.

Product or feature:
$ARGUMENTS

Read context/team-context.md if it exists; otherwise ask whether to use context/examples/team-atlas.md. Ask about high-valued assets, exposure, the security function and regulatory context if missing, and keep the depth proportional. Produce CIA statements, SMART goals, the four phase checklists with owners, tollgates with pass criteria, and a review cadence that fits existing meetings (per sprint, per release, monthly, quarterly, on trigger). Flag where security, legal or compliance must be involved. Never request secrets. Offer to save it to context/drafts/YYYY-MM-DD-security-plan-<product>.md.
