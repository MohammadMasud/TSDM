---
description: Review a team or project budget, find the variance, and prepare scenarios and a recovery plan for senior management (Ch 1)
argument-hint: <budget situation, e.g. "$120K over forecast from contractors", or "use team-atlas">
---
Use the manager-ops-partner subagent with the `budget-and-forecast` skill to review my budget and prepare a plan.

Situation: $ARGUMENTS

Instructions:
1. Read `context/team-context.md` if it exists. If it doesn't, ask whether to use `context/examples/team-atlas.md` ($1.45M annual budget, $120K over forecast because of contractor costs; Dana asked for a plan).
2. Follow Ch 1 "Budgeting and Forecasting": decide whether this is managing a given budget, forecasting the budget needed, or both. Itemize direct costs granularly (people by role-level rate, licenses, hardware, vendors and consultants), note indirect costs at a high level, and check for a contingency (the book suggests about 10%, or whatever your organization is comfortable with).
3. Use `companions/01-software-development-manager/templates/itemized-budget.md`, and `budget-variance-plan.md` if there's an overrun. Find the variance drivers, then build 2–3 resourcing scenarios with their costs, delivery impact and risks so senior management can choose.
4. Draft the talking points for the conversation with my manager.
5. Save to `context/drafts/YYYY-MM-DD-budget-review.md`.

Use blended role-level rates; never paste individual salaries or other compensation into an AI tool. Flag anything that needs finance or HR (for example, contractor contract terms).
