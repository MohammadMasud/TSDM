---
name: hiring-plan-and-scorecard
description: Use when a software development manager needs to justify or plan a hire: track current allocations, forecast demand a quarter ahead with a buffer, design an interview loop with Talent Acquisition, build an objective interview scorecard (Strongly Yes / Yes / No / Strongly No), roll up panel feedback, and plan the new hire's 30-60-90-day onboarding. Grounded in TSDM Chapter 1, "Hiring management" and "Hiring steps".
---

# Hiring plan and scorecard

Book grounding: Chapter 1 › Spectrum of Manager's role › Hiring › *Hiring management* and *Hiring steps*. Templates live in `companions/01-software-development-manager/templates/`.

## Steps
1. **Set the context.** Read `context/team-context.md`, or offer Team Atlas (`context/examples/team-atlas.md`). Find where the user is on the hiring spectrum. Are they a panelist, a co-owner with their senior manager, or the end-to-end hiring manager? Scale the help to match.
2. **Track allocations.** Fill `allocation-and-demand-forecast.md` (Part A). List each direct report by role label, their current project allocations as percentages, and when each ends. Flag anyone above 100%, any shared people (for example, Atlas's DevOps engineer is 50% on another team), and any single points of failure.
3. **Forecast demand.** Do this at least a quarter ahead (Part B). Work with project managers, the product owner and other stakeholders on upcoming work in role-months. Add a **buffer** for ad hoc demand (suggest 10–20% and ask what fits the organization). The gap between demand and supply is the hiring case.
4. **Know the HR boundaries.** Ask what the company's hiring process and norms are: the approval chain, requisition rules, who screens, the recruiting system, and the rules on references and offers. Write them down as "boundaries we won't cross".
5. **Design the loop with Talent Acquisition.** Use `interview-loop-plan.md`: the stages, the duration, an owner for each stage, and a panel with **diverse technical and leadership skills**. Give each competency area to exactly one interviewer, so every area is covered without repetition.
6. **Write the objective criteria up front.** Use `interview-scorecard.md`. Cover the four areas the book names: **Technology**, **Behavioral** (self-driven, challenge taker, independent, learning mindset), **Communication** and **Culture fit**. For each area, write 2–4 questions and describe what "Strong / Meets / Weak" evidence looks like. Every interviewer gives one overall status: **Strongly Yes, Yes, No or Strongly No**, with no "maybe".
   - Coach the user to define culture fit as observable working behaviors aligned to team values ("culture add"), never "people like us".
7. **Roll up and decide.** Use `panel-feedback-rollup.md`. Collect the statuses before anyone discusses the candidate, to avoid anchoring. Then hold a quick call to go over each interviewer's summary. The manager makes the decision against the criteria written in step 6, and tells the panel the decision and the reasoning if that's needed.
8. **Follow HR's process** for the offer, the background checks and the paperwork.
9. **Welcome and plan 30-60-90.** Use `30-60-90-onboarding-plan.md`: formalize the welcome, assign an onboarding buddy, and set goals and check-in dates for days 30, 60 and 90.

> 🆕 Beyond the book: AI can help draft question banks, interviewer briefing notes and the requisition justification from the forecast. Never paste candidate CVs, names or interview notes into an AI tool, and never let an AI rank candidates. Decide whether candidates may use AI tools in take-home or live exercises, and tell every candidate the same rule.

## Questions to ask
- Which projects drive the need, and what happens if we don't hire this quarter?
- What does the HR or Talent Acquisition process require (stages, approvals, timelines)?
- Who is available for the panel, and which leadership perspective is missing?
- What are the 3–5 must-have skills versus nice-to-haves for this role?
- How will the new hire reduce a risk (such as a bus factor), not just add capacity?

## Output format
1. Allocation table, then the quarter-ahead demand table with the buffer, then the gap statement (1–2 sentences).
2. Interview loop table (stage, interviewer role, areas, duration).
3. Scorecard (areas × questions × evidence anchors, plus the overall status).
4. Roll-up procedure and a decision-meeting agenda.
5. 30-60-90 plan outline.

Save to `context/drafts/YYYY-MM-DD-<role>-hiring-plan.md`.

## Quality check
- [ ] Every competency area has an owner on the panel, and none is tested twice by accident.
- [ ] The criteria were written before any interviews, with observable evidence anchors.
- [ ] The statuses are only Strongly Yes, Yes, No and Strongly No.
- [ ] Culture fit is defined in behavioral terms.
- [ ] The HR boundaries are listed, and the plan respects them.
- [ ] No candidate names or personal data appear. Role labels only.
- [ ] The 30-60-90 plan has dated check-ins and a named buddy role.
