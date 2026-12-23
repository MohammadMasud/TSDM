---
name: hld-intake
description: Take a requirement into the design review process. Check requirement quality (GIGO), capture a high-level effort estimate, run the Architecturally Significant Requirement (ASR) test, and shape a minimal High-Level Design that conveys the solution's intent, then decide the review level and schedule. Use when a story, epic or defect arrives and someone asks "do we need a design review?". Based on Chapter 6.
---

# HLD intake

Chapter 6: the design process starts at the requirement (garbage in, garbage out). The HLD's goal is to convey the **intent** of the solution before implementation, with as little as needed. Not every requirement needs architecture analysis; the **ASR test** decides.

## Steps
1. **Load context** (`context/team-context.md`, or offer `context/examples/team-atlas.md`). Ask for the requirement (story, epic or defect) and any existing sketch or notes.
2. **Requirement review (GIGO).** Check: who is the user and what outcome do they need? Are acceptance criteria present? Are non-functional expectations stated (security, performance, availability)? Are dependencies and constraints known? List gaps as questions for the PO. If gaps are serious, stop here and recommend clarifying first; designing on a garbage requirement wastes everyone's time.
3. **High-level effort estimate.** Capture a T-shirt size or Fibonacci range with its margin of error. Note it sits at the wide end of the cone of uncertainty and will narrow after design.
4. **ASR test.** Ask each question below and record yes / no / unsure with a one-line reason. Any "yes" makes it an ASR. Any "unsure" is a question for a tech lead.
5. **Decide the path.**
   - **Not an ASR**: go to development planning. Record the decision and reasons (so it's visible if questioned later).
   - **ASR**: shape the HLD (step 6) and plan the detailed design and review.
6. **Shape a minimal HLD** with `companions/06-design-review/templates/hld-template.md`: the intent in 3–5 sentences, a box sketch (components and integrations; describe in words or ASCII if no diagram tool), key decisions and alternatives considered, quality attributes affected, risks and open questions. Push back on length: "Does this sentence help the reviewer understand the intent?"
7. **Choose the review level** by risk:
   - *Async written review*: low-to-moderate risk, one team, reversible decisions.
   - *Review meeting (30–45 min)*: significant non-functional impact, new library or tool, data model or public API change.
   - *Formal review or Architectural Review Group*: cross-team impact, security-critical (authentication, SSO, data protection), hard-to-reverse decisions.
8. **Schedule it in the cadence.** Propose a date synced with the sprint: ideally during backlog grooming of the sprint before implementation, so the story can meet the Definition of Ready. Name the reviewers (by role) and the designer who will present.
9. **Save** to `context/drafts/YYYY-MM-DD-<feature>-hld.md`.

> 🆕 Beyond the book: if the user pastes a draft HLD, act as a first-pass AI reviewer. Check it against the template, flag missing quality attributes and unstated assumptions, and propose one or two alternatives the designer could mention. Tell the user this is preparation for the human review, not a replacement.

## ASR test questions
1. Does it implement a large new functionality?
2. Does it change existing functionality in a way that affects the current system architecture?
3. Does it add significant design or implementation change, such as a new tool, framework or library?
4. Does it have non-functional impact: security, performance, availability, scalability, testability?
5. Does it change a public API interface?
6. Does it change the data model (add or drop columns or tables, add views, change relationships)?
7. Does it change a class, method or module that many others depend on?
8. Does it change UI or UX in a way customers will notice?

## Questions to ask
- What's the requirement, and who's the user? Can you paste the story and acceptance criteria?
- Which systems, services or teams does it touch?
- Any security, compliance or performance expectations?
- Who would naturally design it, and who should review it?
- When does the team want to start building (which sprint)?
- Is there pressure to skip the review? What's driving it?

## Output format
1. Requirement summary and quality gaps (questions for the PO)
2. High-level estimate with margin of error
3. ASR test table (question | answer | reason)
4. Decision: ASR or not, with path
5. Minimal HLD (if ASR): intent, sketch, key decisions and alternatives, quality attributes, risks, open questions
6. Review plan: level, reviewers (roles), presenter, date, link to sprint cadence

## Quality check
- [ ] Requirement gaps were checked before any design discussion.
- [ ] The estimate shows a range or margin of error.
- [ ] Every ASR question has an answer and a reason.
- [ ] The HLD states the intent in a few sentences and fits on 1–2 pages.
- [ ] At least one alternative is mentioned for each key decision.
- [ ] The review level matches the risk, and the date fits the sprint cadence.
- [ ] Security is involved if authentication, SSO or sensitive data is in scope.
