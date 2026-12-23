---
description: Create a 30-60-90 day onboarding plan with goals and check-ins for a new team member (Ch 1 hiring steps)
argument-hint: <new hire's role label, start date, team context>
---
Use the manager-ops-partner subagent with the `hiring-plan-and-scorecard` skill (final step: welcoming and the 30-60-90 plan) to create an onboarding plan for a new team member.

New hire and context: $ARGUMENTS

Instructions:
1. Read `context/team-context.md` if it exists. If it doesn't, ask whether to use `context/examples/team-atlas.md` (the new backend developer joining Sam Rivera's team).
2. Follow Ch 1: "formalize the welcoming of a new member to the team" and plan 30-60-90-day goals and check-ins. Ask about the role, the starting project, a buddy (role label), access and setup needs, and the first deliverable that would build confidence.
3. Fill in `companions/01-software-development-manager/templates/30-60-90-onboarding-plan.md`: week-1 welcome checklist, goals for each phase that are specific and measurable, check-in dates, and how the plan connects to the career development plan later.
4. Point out bus-factor relief opportunities (in Team Atlas: the billing module and the deployment pipeline) as later onboarding goals, not week-1 burdens.
5. Save to `context/drafts/YYYY-MM-DD-onboarding-<role>.md`.

Use role labels only. This is for a new hire; for your own first quarter as manager, use `/first-90-days`.
