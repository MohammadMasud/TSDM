---
name: weekly-status-report
description: Draft an honest weekly project status report with an overall RAG rating, RAG by dimension (scope, schedule, budget, quality, team), milestones planned vs forecast, top risks and issues, decisions and asks, aligned with the book's Manager's Aid weekly status deck. Can draft from pasted tracker, sprint or git activity. Use every week for active projects or before a steering or sponsor update. Based on Chapter 4 (Communication Plan, Monitoring & Controlling).
---

# Weekly status report

Chapter 4: the communication plan is "a pulse check of a solid project management plan", and "the last thing the stakeholders want to see from you as a manager is a long awkward silence on the project's status". You monitor everything: risks, scope and change, cost, quality, and above all team health. This skill produces a report that matches the structure of the Manager's Aid [weekly status deck](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Template-Project%20Weekly%20Status%20Dashboard%20-Week-of-DDMMMYYYY.pptx), so it can be pasted into the slides or sent as an email.

## RAG definitions (agree these with your sponsor once)
- **Green**: on track; no help needed.
- **Amber**: at risk; the team has a recovery plan it can execute itself, or a decision is needed soon.
- **Red**: off track; the milestone, budget or quality target will be missed without a decision or help from outside the team.
- The **overall** RAG is never better than the worst dimension without a written reason.

## Steps
1. **Load context** and last week's status if the user has one (ask them to paste it). Status is a trend, not a snapshot.
2. **Gather facts.** Ask the questions below, or accept pasted material.

   > 🆕 Beyond the book: if the user pastes an issue tracker export, sprint report, burndown numbers, pull request or git activity summary, or meeting notes, extract completed work, slipped items, new risks, decisions made and open asks. Mark each line as **[from data]** or **[inferred]**. Don't equate activity volume with milestone progress, and don't guess at individuals' performance from commit counts.
3. **Rate each dimension** (scope, schedule, budget, quality, team health) with a one-line reason. Propose the colors, then ask the manager to confirm. If the manager wants a greener color than the facts support, say so kindly and explain the risk of "watermelon" reporting.
4. **Milestones**: list the next 3–5 with baseline date, current forecast and confidence. Highlight any forecast that moved.
5. **Risks and issues**: pull the top 3–5 from the RAID log (skill `raid-log`), each with owner and response.
6. **Decisions and asks**: write each ask so the reader can say yes or no ("Approve moving the reporting milestone from 15 May to 29 May" not "need help with timeline").
7. **Weather forecast**: add one line on what could change the color in the next 2–4 weeks.
8. **Write two versions**: (a) the full report from `companions/04-project-management/templates/weekly-status-rag.md`, (b) a 5-line executive summary for email or the deck's summary slide.
9. **Save** to `context/drafts/YYYY-MM-DD-<project>-status.md`.

## Questions to ask
- What was completed this week against the plan? What slipped, and why?
- Any change in scope (added, removed, requested)? Is there a change request?
- Budget: spend to date vs plan, and forecast at completion (if you have access)?
- Quality: escaped defects, incidents, test coverage or test-phase concerns?
- Team health: anything from one-on-ones or standups (fatigue, conflict, absences, a shared engineer pulled away)? Describe it at team level, without personal details.
- Which milestone dates changed?
- What do you need from the reader of this report?

## Output format
```
Project: <name> | Week of <DD MMM YYYY> | Overall: <G/A/R> (last week: <G/A/R>)
Summary (3 lines)
Dimension RAG: Scope <> | Schedule <> | Budget <> | Quality <> | Team <> (one-line reason each)
Accomplishments this week
Planned next week
Milestones: name | baseline | forecast | confidence | status
Top risks & issues: ID | description | owner | response | status
Decisions & asks: ask | from whom | by when
Weather forecast (next 2–4 weeks)
```

## Quality check
- [ ] The overall RAG is consistent with the dimensions, or the difference is explained.
- [ ] Every amber or red has a recovery action or an explicit ask.
- [ ] Every ask is yes/no-able, with an owner and a date.
- [ ] Milestone movements are visible (baseline vs forecast), not silently re-baselined.
- [ ] Team health is reported at team level, with no personal or sensitive details.
- [ ] Data-derived statements are distinguished from inferences.
- [ ] The executive summary is readable in 30 seconds.
