---
name: scrum-health-check
description: A manager's diagnostic of a Scrum team across roles (PO, SM, developers), artifacts (user story, task, product backlog, sprint backlog, DoR, DoD, burndown, velocity), events (sprint, grooming, planning, daily scrum, review, retro) and prerequisites (CI/CD, culture, respect). Applies the book's litmus tests, flags anti-patterns, separates symptoms from causes and proposes up to 3 experiments. Use when velocity drops, sprints keep failing, or Scrum feels like ritual. Based on Chapter 7.
---

# Scrum health check

Chapter 7: many teams use every Scrum event "religiously" but never become a self-organized team, because they don't understand the purpose of each element. This check looks at purpose, using the author's litmus tests, and produces a small number of experiments rather than a lecture.

## Steps
1. **Load context** (`context/team-context.md`, or offer `context/examples/team-atlas.md`).
2. **Gather data.** Ask for what's available (see questions). Missing data is itself a finding (e.g., "nobody tracks tasks added mid-sprint").

   > 🆕 Beyond the book: if the user pastes a ticket export or sprint report, compute committed vs completed per sprint, carry-over, stories added after sprint start, and the share of tasks created after day 1. Show the calculations, and present patterns as hypotheses. Never derive individual performance from it.
3. **Read the velocity trend.** Compute the average, the last-3 average, and the change. Ask about capacity changes (holidays, people shared or leaving, onboarding) before calling a drop a problem. Look for discontinuities (a sudden drop often has an event behind it).
4. **Score the scorecard** (`companions/07-agile-scrum/templates/scrum-health-scorecard.md`): 0 = absent or anti-pattern, 1 = partly, 2 = healthy, with evidence for each line.
5. **Apply the litmus tests** and flag anti-patterns:
   - SM can't take 2 weeks off without hurting velocity → self-organization gap.
   - Tasks assigned, not pulled → developers not ready for Scrum.
   - Tasks > 8 hours, or > 20% of tasks created mid-sprint → planning and grooming gap.
   - < 2–3 sprints of ready stories → grooming gap; stories added without the PO → backlog ownership gap.
   - PO adds to the sprint without developer agreement and trade-off → sprint sovereignty gap.
   - Daily scrum used as status reporting, or over 15 minutes → purpose lost.
   - Demo used to show stories to the PO for the first time → review purpose lost; stories closed late, burndown cliff.
   - Retro produces long lists and no tried experiments → kaizen broken.
   - No CI/CD, no executive sponsorship, people treated as fungible → prerequisites missing.
6. **Symptoms → causes.** Build a short causal chain for the main symptom with evidence, e.g., "Velocity down (symptom) ← mid-sprint additions displace committed stories (cause, evidence: 3 of the last 4 sprints) ← no agreed trade-off rule with the PO (root)."
7. **Propose at most 3 experiments**, each with: what changes, owner (role), measure, review date (1–2 sprints). Prefer experiments the team chooses in its retro; the manager's role is to support the SM and PO, not to dictate.
8. **Name the people side** at team level: e.g., "A key developer stretched across billing and SSO", "test time squeezed", "a remote member left out of planning". Hand off individual conversations.
9. **Save** to `context/drafts/YYYY-MM-DD-scrum-health.md`.

## Questions to ask
- Velocity (points completed) for the last 6+ sprints? Committed points too? Any capacity changes in those sprints?
- How many stories or tasks were added after sprint start, and by whom?
- Roughly what share of tasks is created in sprint planning? How big are tasks?
- Are tasks assigned by someone, or pulled by developers?
- How many sprints' worth of stories meet the DoR right now?
- Do you have a written DoR and DoD? Are they followed?
- How long are planning, daily scrum, review and retro, and who attends?
- What happened to last retro's action items?
- Incidents, escaped defects, or testing squeezed at the end of sprints?
- CI/CD status? Executive sponsorship for Scrum?

## Output format
1. Data summary (velocity table, average, last-3 average, trend; other metrics)
2. Scorecard (roles, artifacts, events, prerequisites) with scores and evidence
3. Anti-patterns flagged (with the litmus test that reveals each)
4. Symptom → cause chain(s) with evidence and confidence
5. Up to 3 experiments (change, owner, measure, review date)
6. People-side observations (team level) and hand-offs
7. Data to start collecting

## Quality check
- [ ] Capacity changes were checked before interpreting velocity.
- [ ] Every score has evidence, or is marked "unknown".
- [ ] Each anti-pattern cites the book's litmus test.
- [ ] Causes are separated from symptoms, with confidence levels.
- [ ] No more than 3 experiments, each with owner, measure and review date.
- [ ] Velocity is not used to judge individuals or compare teams.
- [ ] Recommendations support the SM and PO rather than bypass them.
