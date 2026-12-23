---
description: Build or review a RAID log (Risks, Assumptions, Issues, Dependencies) with owners and response strategies
argument-hint: <project name, or paste your existing RAID log to review>
---
Use the project-management-companion subagent and follow the `raid-log` skill.

Project or existing log:

$ARGUMENTS

If I pasted a log, review it against the skill's quality check first and show me the gaps. Otherwise, harvest items with me, score them (likelihood × impact), give each a response (avoid, transfer, mitigate, accept), an owner role and a review date, and list the top 5 for this week's status. Save to `context/drafts/YYYY-MM-DD-<project>-raid.md`.
