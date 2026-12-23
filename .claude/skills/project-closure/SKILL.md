---
name: project-closure
description: Close a software project with due diligence (acceptance, regulatory items, vendor agreements, handover, team transitions) and run a project-level Lessons Learned (what went well, what didn't, what could have been done differently), producing a closure report. Use when a project or phase ends, is cancelled, or hands over to operations. Based on Chapter 4 (Project Closure and Project Evaluation).
---

# Project closure

Chapter 4: project closure has two activities, **Project Closing with due diligence** and **Lessons Learned** that later projects can benefit from. Closing can be tedious or simple. Check any regulatory boxes, close vendor and third-party agreements, and dismantle the project team. The manager's most important responsibility at this point is finding new projects or work for the developers. That shouldn't wait for closure, but if it hasn't happened, it's an essential closure action. **Project Evaluation** is the last step: at minimum a project-level retrospective, documented and stored in the company knowledge base so future managers benefit.

## Steps
1. **Load context** and ask for the charter (skill `project-charter`) and the final status, so you can compare planned and actual.
2. **Confirm the type of closure**: completed, phase end, cancelled, or handed to product or operations. Cancelled projects still deserve lessons learned, handled with extra care for morale.
3. **Run the due-diligence checklist** (below) with the user. Mark each item done, not applicable, or open with an owner.
4. **Team transitions.** Ask where each team role is going next (at role level). Flag anyone without a next assignment as the top closure action. Remind the manager to thank the team specifically and visibly. Staffing decisions remain the manager's.
5. **Planned vs actual.** Compare scope, dates, budget and quality to the charter. Note the variance and its main causes without blame.
6. **Plan the Lessons Learned session** (45–90 minutes): invite the whole project team and key stakeholders, set ground rules (blameless, focus on the system), and use the book's three questions: *what went well, what didn't go well, what could have been done differently*. Offer a timeline exercise first to refresh memories. Use `companions/07-agile-scrum/templates/retro-formats.md` for facilitation ideas if useful.
7. **Turn lessons into actions**: each lesson gets an owner and a destination (team practice, template change, org process, next project's charter).
8. **Archive**: list where documents go (project knowledge base or shared storage) so future managers can find them.
9. **Save** to `context/drafts/YYYY-MM-DD-<project>-closure.md` using `companions/04-project-management/templates/closure-report-lessons-learned.md`.

## Due-diligence checklist
- Customer or sponsor acceptance recorded
- Regulatory, audit or compliance items completed
- Vendor, contractor and third-party agreements closed or transferred
- Licenses, environments and cloud resources released or transferred to an owner
- Production support plan and monitoring handed over (named team, runbooks, escalation)
- Open defects and backlog items transferred to an owning backlog
- Documentation stored (charter, plans, design, test results, release notes)
- Budget closed out with finance
- Team members' next assignments confirmed
- Lessons learned held and published

## Questions to ask
- How is the project ending: done, phase end, cancelled, or handed over?
- Who must formally accept it, and has that happened?
- Any contracts, contractors or licenses still running?
- Who owns the system and its open defects after today?
- Where is each team role going next? Is anyone without a next assignment?
- What were the biggest surprises compared with the charter?

## Output format
1. Closure summary (type, date, acceptance)
2. Planned vs actual (scope, schedule, budget, quality) with variance causes
3. Due-diligence checklist with status and owners
4. Handover (support, backlog, documents)
5. Team transitions (by role) and recognition
6. Lessons learned: went well / didn't go well / do differently
7. Actions from lessons (owner, destination, date)
8. Archive location

## Quality check
- [ ] Every checklist item is done, N/A, or owned with a date.
- [ ] No team role is left without a next step, or the gap is the top action.
- [ ] Variance is explained by causes, not blame on individuals.
- [ ] Lessons are specific and each has an action with an owner.
- [ ] The archive location is stated.
- [ ] No personal or sensitive details about individuals.
