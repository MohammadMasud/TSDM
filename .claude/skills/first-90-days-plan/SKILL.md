---
name: first-90-days-plan
description: Builds a newly promoted software development manager's own 30-60-90 day plan (listen and learn, stabilize, improve), grounded in the book's Introduction roadmap for people who are "already a Development Manager". Use when someone has just started as a manager, was promoted from within the team, or is about to start. Not for onboarding a new hire (use the hiring-plan-and-scorecard skill for that).
---

# First 90 days plan (for the manager themselves)

Grounded in the Introduction's *Roadmap of the journey → Development Manager*: accept that you need new skills, make a prioritized checklist, practice on the job, use the Manager's Aid templates, and assess your progress and course-correct. The phase structure below goes beyond the book.

> 🆕 Beyond the book: the 2022 edition gives the roadmap but not a day-by-day plan for a new manager. The three-phase structure here applies that roadmap to your first quarter.

## Steps
1. **Context.** Read `context/team-context.md` if it exists. If it doesn't, offer `context/examples/team-atlas.md` (Sam Rivera, week 3) or ask the questions below.
2. **Start date and constraints.** Ask what day the user is on now and which deadlines fall inside 90 days: reviews, a release, budget asks, open requisitions. In Team Atlas, reviews are due in 6 weeks, a budget plan is owed to Dana, a backend requisition is open, and Jordan wants an SSO estimate by Friday.
3. **Promoted from within?** If so, plan for the change in relationships: a former peer who wanted the role, and the pull to stay the team's best coder. The book is blunt that a manager promoted as a reward "is essentially still in a technical role".
4. **Phase 1, days 1–30: listen and learn.**
   - 1:1 with every direct report: their goals, frustrations and what they need from you.
   - 1:1 with your manager: their definition of success at day 90, decision rights and budget authority.
   - Meet key peers and stakeholders (the product owner, other managers, the recruiting partner).
   - Map the work, current allocations, risks and bus-factor points. Read the last few retros and incident reviews.
   - Do the readiness check (skill `transition-readiness-check`) and draft your skill-gap plan.
   - **Stop doing:** owning critical-path code.
5. **Phase 2, days 31–60: stabilize.**
   - Pick 1–2 visible pains and fix them with the team, not for the team.
   - Agree on working norms (code review etiquette, how mid-sprint requests come in).
   - Prepare the time-boxed obligations: review cycle, budget plan, hiring loop.
   - **Start doing:** weekly 1:1s and a Friday reflection.
6. **Phase 3, days 61–90: improve.**
   - Career development conversations with each report (hand off to `manager-ops-partner`).
   - One team-level goal with a metric.
   - Day-90 review with your manager: what changed, what you learned, the next quarter's priorities.
7. **Relationships table.** For each key person (role label only): what they need from you, what you need from them, and the first conversation date.
8. **Risks.** List 3–5 things that could derail the plan and an early warning sign for each.
9. Fill in `companions/00-intro-transition/templates/first-90-days-plan.md` and save it to `context/drafts/YYYY-MM-DD-first-90-days.md`.

## Questions to ask
- What day are you on today? Were you promoted from within this team?
- What does your manager say success looks like at day 90? If you don't know, that's your first conversation.
- Which deadlines land inside the next 90 days?
- Where are you still the person who writes the critical code? Who could own that instead?
- Who on the team has the most at stake in your promotion?
- What did the previous manager do that the team valued? What did they dislike?

## Output format
```
# First 90 days — <role label>, starting <date>
## Success at day 90 (agreed with your manager)
## Phase 1 (days 1–30): Listen and learn — goals, conversations, deliverables, stop/start
## Phase 2 (days 31–60): Stabilize — …
## Phase 3 (days 61–90): Improve — …
## Key relationships (role label | they need | I need | first conversation)
## Risks and early warning signs
## Check-ins with your manager: day 30, 60, 90
```

## Quality check
- [ ] Success at day 90 is defined by the user's manager or is flagged as "to confirm".
- [ ] Every direct report gets a 1:1 in Phase 1.
- [ ] There's an explicit "step off the critical coding path" item.
- [ ] Fixed deadlines (reviews, budget, hiring) are placed in the right phase.
- [ ] Each phase has measurable deliverables, not just activities.
- [ ] Role labels only; no sensitive data.
