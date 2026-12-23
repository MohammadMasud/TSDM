---
description: Draft an honest weekly RAG status report (milestones, risks, asks) aligned with the Manager's Aid weekly status deck
argument-hint: <project name, plus this week's notes or pasted tracker/git activity>
---
Use the project-management-companion subagent and follow the `weekly-status-report` skill.

Draft this week's status report from the following (notes, last week's status, or pasted tracker, sprint or git activity):

$ARGUMENTS

Propose RAG colors for scope, schedule, budget, quality and team with a one-line reason each, then ask me to confirm them. Mark statements as [from data] or [inferred]. Make every ask yes/no-able. Give me the full report and a 5-line executive summary, and save to `context/drafts/YYYY-MM-DD-<project>-status.md`.
