---
name: project-charter
description: Draft a lightweight Project Charter that formally authorizes a software project. It records business value, objectives, the scope of project deliverables, milestones, budget, stakeholders, risks and approval. Use at project initiation, or when a project is already running without one. Based on Chapter 4 (Project Initiation).
---

# Project charter

Chapter 4 says: create a Project Charter "regardless of being asked or not". It can be a formatted document or a careful email to your superior or customer, but do it meticulously, because everyone will forget why the project exists, how much was agreed to spend, for how long, and what the expected outcome was.

## Steps
1. **Load context.** Read `context/team-context.md` if it exists. Otherwise offer `context/examples/team-atlas.md` or ask for the basics.
2. **Choose the format.** Ask: "Email-style charter (one page, fast) or the full template (more traceable)?" Default to the full template in `companions/04-project-management/templates/project-charter.md` if the project has a budget over a few weeks of team cost or an external customer.
3. **Ask the questions below**, at most 6 at a time. Record anything unknown as an *open question* with an owner rather than inventing it.
4. **Separate project scope from product scope.** List the project's *deliverables* (business case, charter and plans, wireframes, technical design document, test strategy and plan, training plan and materials, implementation and support plan). Product features belong in the product backlog; reference it, don't copy it.
5. **Map stakeholders** into four groups: who funds it, who uses it, who approves it before commissioning, and who could resist it. Include a short engagement note for any resister.
6. **Capture budget and duration.** If the manager owns the budget, include a budget section with the source of the number (for example the Manager's Aid [Project Cost Estimation Template](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Project%20Cost%20Estimation%20Template.xlsx)). Note the estimate's confidence; early estimates sit at the wide end of the cone of uncertainty (Chapter 8).
7. **List the top 3–5 risks and assumptions**, and seed the RAID log (skill `raid-log`).
8. **Define approval.** Name the approver by role and how approval will be recorded (signature, email reply, ticket).
9. **Save** to `context/drafts/YYYY-MM-DD-<project>-charter.md` and offer a 5-line email summary for the sponsor.

## Questions to ask
- What business problem does this solve, and what is the measurable value (revenue, retention, cost, compliance)?
- What does "done" look like for the project? How will the sponsor judge success?
- What is the fixed constraint: date, budget or scope? (Usually only one can be truly fixed.)
- Who is paying, who will use it, who signs off, and is anyone likely to resist?
- What budget and duration were agreed or proposed, and how firm are they?
- Is there a dedicated Project Manager? If so, who owns the charter document?
- Which deliverables beyond working software are expected (training, documentation, migration, support handover)?
- Any regulatory, contractual or security obligations?

## Output format
Use the template sections:
1. Project name, version, date, author (role)
2. Purpose and business value
3. Objectives and success measures (SMART where possible)
4. Scope of project deliverables (in scope, out of scope)
5. Milestones (target dates, with confidence)
6. Budget and duration (with source and confidence)
7. Stakeholders (funds, uses, approves, may resist) with engagement notes
8. Key risks, assumptions, dependencies and constraints
9. Governance: PM or manager, status cadence, escalation path
10. Approval: approver role, method, date
11. Open questions (owner, due date)

## Quality check
- [ ] The business value is stated in the sponsor's terms, not technical ones.
- [ ] Project deliverables are listed separately from product features.
- [ ] Every stakeholder group (funds, uses, approves, may resist) has at least one entry, or a note that none was found.
- [ ] Budget and dates show their source and confidence; nothing is invented.
- [ ] Each risk has an owner (role) and a first response.
- [ ] Approval method is explicit.
- [ ] Open questions have owners.
- [ ] No names or personal data of real people; roles only.
