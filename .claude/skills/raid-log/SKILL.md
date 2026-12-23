---
name: raid-log
description: Build or review a RAID log (Risks, Assumptions, Issues, Dependencies) for a software project, with an owner, a response strategy (avoid, transfer, mitigate or handle head on) and a review cadence for each item. Use at planning time, when status starts slipping, or before a steering meeting. Based on Chapter 4 (Project Risk Management Plan and Monitoring & Controlling).
---

# RAID log

Chapter 4's risk management plan says how risks are identified, tracked and mitigated across the project's life. The **risk register** gives each risk a **risk owner** who takes it to a closed state. Not every risk is handled the same way: some can be **avoided**, some **transferred** to a third party, and the rest handled **head on**. The RAID log extends the risk register with assumptions, issues (risks that have happened) and dependencies, so the manager can "weather forecast" the project.

## Steps
1. **Load context** (`context/team-context.md`, or offer Team Atlas). Ask whether a RAID log already exists; if so, ask the user to paste it and review it rather than starting over.
2. **Harvest items** using the prompts below. Encourage the user to include people-side risks (single points of failure, burnout, a shared engineer) as well as technical and commercial ones.
3. **Classify** each item as R, A, I or D. An issue is a risk that has materialized; move it, don't duplicate it.
4. **Score risks** with Likelihood (1–3) × Impact (1–3) = Exposure (1–9). Exposure 6–9 is red, 3–4 amber, 1–2 green.
5. **Choose a response** for every risk: *Avoid* (change the plan so it can't happen), *Transfer* (to a vendor, insurer, another team, with their agreement), *Mitigate* (reduce likelihood or impact) or *Accept / handle head on* (with a contingency trigger). Write the next concrete action.
6. **Assign an owner** (a role, one person) and a review date for every item. Unowned risks are wishes.
7. **Test assumptions**: for each assumption, note how and by when it will be validated, and what becomes a risk if it proves false.
8. **Dependencies**: record who provides what, by when, and how you'll know it's late.
9. **Set the routine**: agree a review cadence (weekly for active projects) and which items go to the weekly status (top 3–5 by exposure).
10. **Save** to `context/drafts/YYYY-MM-DD-<project>-raid.md` using `companions/04-project-management/templates/raid-log.md`.

## Questions to ask
- What would make you miss the next milestone? What would make you miss the final date?
- Who or what is a single point of failure (bus factor of 1)?
- What are you assuming about the customer, the team, the budget or the technology that you haven't confirmed?
- Which other teams, vendors or approvals do you need, and by when?
- What has already gone wrong (issues) and is it being handled?
- Which risks belong to someone else (another team, a vendor) and have they accepted them?
- What macro factors (company priorities, competing projects, budget pressure) could change this project?

## Output format
A table per section (or one table with a Type column):

| ID | Type | Description (cause → event → effect) | L | I | Exp | Response | Next action | Owner | Review date | Status |
|---|---|---|---|---|---|---|---|---|---|---|

Then: **Top 5 for this week's status**, **Assumptions to validate this week**, and **Items to escalate** (with the specific ask).

## Quality check
- [ ] Every risk is written as cause → event → effect, not a vague worry ("pipeline" vs "Only one engineer can change the pipeline, so if they're unavailable, releases stop").
- [ ] Every item has exactly one owner (a role) and a review date.
- [ ] Every risk has a response type and a concrete next action.
- [ ] Issues are not still listed as risks.
- [ ] At least one people-side or team-health risk was considered.
- [ ] Transferred risks name who accepted them.
- [ ] Top items are ready to drop into the weekly status (skill `weekly-status-report`).
