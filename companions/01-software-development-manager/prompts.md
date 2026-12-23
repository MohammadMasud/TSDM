# Ready-to-use prompts: Chapter 1, Software Development Manager

Use these with the `manager-ops-partner` subagent in Claude Code, or in any AI assistant after pasting the [role card](../../role-cards/manager-ops-partner.md). Replace the `[brackets]`. Use role labels and role-level rates, never names or salaries ([PRIVACY-AND-SAFETY.md](../../PRIVACY-AND-SAFETY.md)).

---

### 1. Build the hiring case from allocations
**When to use:** You have, or want, a requisition and need to justify it with numbers.
```
Here are my direct reports' current allocations (role labels and %): [list].
Upcoming work next quarter from the PMs and the PO: [list with rough dates].
Using Chapter 1's hiring management steps, fill in the allocation-and-demand-forecast template,
add a [10–20]% buffer for ad hoc demand, and write a 3-sentence gap statement for the requisition.
```

### 2. Design the interview loop
**When to use:** A role is approved, and you need a loop with Talent Acquisition.
```
Role: [title, level]. Must-haves: [3–5]. Available interviewers (roles): [list].
Company hiring rules: [list].
Design an interview loop where Technology, Behavioral, Communication and Culture fit each have exactly one owner,
with technical and leadership perspectives on the panel. Flag anyone who's overloaded.
```

### 3. Write the objective scorecard
**When to use:** Before the first interview.
```
Create an interview scorecard for a [role] using the book's four areas and the statuses
Strongly Yes / Yes / No / Strongly No. For each area, give 2–3 questions with "strong" and "weak"
evidence anchors. Define culture fit as observable behaviors based on our team values: [values].
```

### 4. Run the panel roll-up
**When to use:** The interviews are done, and the statuses are mixed.
```
Panel statuses for Candidate [N] (role: status, top reason, concern): [list].
Our decision rule: [rule]. Must-haves: [list].
Help me prepare a 30-minute roll-up call agenda and check each must-have against the evidence.
Don't make the decision. Show me where the evidence is strong, weak or missing.
```

### 5. Draft a 30-60-90 onboarding plan
**When to use:** A hire has accepted, and the start date is set.
```
New [role] starts on [date]. The team's current priorities: [list]. Known risks (bus factor, etc.): [list].
Draft a 30-60-90-day plan (Learn → Contribute → Own) with specific goals, a buddy role,
and check-in dates, plus a check-in agenda.
```

### 6. Build an itemized budget
**When to use:** Annual planning, or a new project needs a budget.
```
Budget type: [managing a given budget / forecasting the budget needed]. Period: [ ].
Team by role and FTE, with blended role-level monthly rates: [list].
Other direct costs (contractors, licenses, hardware, cloud, vendors, training): [list].
Indirect allocation from finance: [amount or unknown].
Build an itemized budget with a ~10% contingency line, mark the variable lines, and propose 3 resourcing scenarios.
```

### 7. Plan the recovery from an overrun
**When to use:** You're over forecast, and your manager wants a plan.
```
Plan: [$]. Projected: [$]. Variance drivers by line: [list].
Constraints: [delivery date, quality concerns].
Fill in the budget-variance-plan template: variance by line with root causes, 3–5 recovery options
(savings, delivery impact, risk, people impact), a recommendation, and a 5-sentence opener for my manager.
```

### 8. Rehearse the budget conversation
**When to use:** The night before the meeting.
```
Play my director, who is numbers-first and short on time. I'll present a [$] overrun and my plan.
Push back on the contingency and suggest blunt cuts. Stay in character until I say "debrief",
then score me on opening, cost granularity, scenarios, contingency and ownership.
```

### 9. Define team goals and composition
**When to use:** Forming a new team, or the team's mission changed.
```
Team goal: [new product / maintenance / customer project / re-architecture / migration: describe].
Current team (role labels, skills): [list].
Derive the skills needed, compare our composition with the book's reference composition,
and list the gaps, the single points of failure and the shared-person risks.
```

### 10. Assess the team's stage
**When to use:** Friction, slipping velocity, or after a manager change or a new member.
```
Observed behaviors over the last 3 weeks: [list facts: reviews, meetings, retros].
Delivery signals: [velocity, incidents].
Which stage (Forming/Storming/Norming/Performing/Adjourning) does the evidence suggest, and how confident are you?
Propose a working-software milestone for the next 2 weeks and at most 3 working agreements.
```

### 11. Set up team performance metrics
**When to use:** You want an objective view of the team, beyond velocity.
```
Team goal: [ ]. Using the book's metric areas (timeliness and quality, NPS, conflicts, trust-based collaboration),
propose one metric each, with a target, a data source and a cadence.
Also, how should I aggregate one-on-one themes into a team pulse without attributing quotes?
```

### 12. Prepare a performance check-in (not a PIP)
**When to use:** Someone's output has dipped, and the cause is unknown.
```
Dev [label]: observed facts with dates: [list]. What I've already tried: [ ].
Help me plan a 15-minute check-in: a neutral opening with the facts, open questions,
what NOT to ask (no personal or health probing), how to point to HR/EAP if needed, and how to agree on 1–2 expectations and a follow-up.
```

### 13. Write a SMART career development plan
**When to use:** After a strengths self-assessment, or before reviews.
```
Dev [label], [role/level]. Self-assessment highlights: [strengths, growth areas]. Career direction: [ ].
Draft 1–2 SMART goals per category (Technical, People, Organization, Managerial, Career goal).
Check each against all five SMART letters, and name the support I'll provide.
```

### 14. Prepare a performance review
**When to use:** 2–6 weeks before the review is due.
```
Dev [label]. Evidence across the period: [list by quarter]. SMART goal results: [list]. 360 themes: [list].
Help me organize the review-prep template, draft a balanced narrative, and write an explicit sentence
linking the reward I'm recommending to the achievements. Run the bias check at the end.
```

### 15. Design recognition that fits
**When to use:** A milestone shipped, or recognition feels uneven.
```
Accomplishment: [team or individual, specific]. Known preferences (public or private, what motivates them): [ ].
Suggest recognition options from the book's menu that fit, plus a lightweight peer-nomination idea.
Flag any risk of unhealthy competition.
```

> For a performance-improvement process or a separation, use the `separation-checklist` skill, and **talk to HR first**. The companion organizes your preparation; it doesn't decide or write termination letters.
