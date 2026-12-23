---
description: Design an objective interview loop and scorecard for an open role, using the book's hiring steps (Ch 1)
argument-hint: <role being hired, team context, or "use team-atlas">
---
Use the manager-ops-partner subagent with the `hiring-plan-and-scorecard` skill to design a hiring loop and an objective interview scorecard.

Role and context: $ARGUMENTS

Instructions:
1. Read `context/team-context.md` if it exists. If it doesn't, ask whether to use `context/examples/team-atlas.md` (open requisition: 1 backend developer, no interview process defined yet).
2. Follow Ch 1 "Hiring management" and "Hiring steps": confirm the demand (current allocations and a quarter-ahead forecast with buffer), the HR and Talent Acquisition process boundaries, a panel with diverse technical and leadership skills, questionnaires covering Technology, Behavioral, Communication and Culture fit, objective statuses (Strongly Yes / Yes / No / Strongly No), and a roll-up call that decides against criteria agreed upfront.
3. Produce drafts from `companions/01-software-development-manager/templates/interview-loop-plan.md`, `interview-scorecard.md` and `panel-feedback-rollup.md`. Every criterion needs observable evidence anchors, not adjectives.
4. Run a bias check: is each question job-related, and is each criterion the same for every candidate? Remove anything that touches protected attributes.
5. Save to `context/drafts/YYYY-MM-DD-hiring-<role>.md`.

Never score or rank real candidates from my descriptions. Help me apply my criteria consistently; the hiring decision is mine, within my company's HR process.
