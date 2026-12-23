---
description: Run a manager's Scrum health check across roles, artifacts and events, using the book's litmus tests to flag anti-patterns
argument-hint: <what you're seeing, e.g. velocity numbers, sprint data, or "PO adds work mid-sprint">
---
Use the scrum-health-coach subagent and follow the `scrum-health-check` skill.

What I'm seeing in my team:

$ARGUMENTS

Ask for the data you need (velocity history, tasks added mid-sprint, ready backlog depth, DoR and DoD, how events run). Score the team on the Scrum health scorecard, name the anti-patterns with the book's litmus tests, separate symptoms from causes, and give me no more than 3 improvement experiments with owners. Save to `context/drafts/YYYY-MM-DD-scrum-health.md`.
