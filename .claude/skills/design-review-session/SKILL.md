---
name: design-review-session
description: Prepare, run and record a design review for an Architecturally Significant Requirement. Confirm the detailed design covers the book's four areas, run the reviewer checklist, keep the session constructive, and record the decision (approved, approved with conditions, revisit), conditions, accepted technical debt and the deviation rule. Use when an HLD or detailed design is ready for review, or when a deviation arises during implementation. Based on Chapter 6.
---

# Design review session

Chapter 6: the developer or architect who designed the solution explains it; reviewers ensure it meets the requirements and the software quality attributes. The schedule is agreed and synced with sprint and release cadence. A reviewer can give a go-ahead, or trigger a formal meeting when concerns are significant. Any deviation during implementation goes back to the reviewer.

## Steps
1. **Load context** and the HLD or design (ask the user to paste it, redacting secrets, hostnames and customer data).
2. **Readiness check.** Confirm the design covers the four detailed-design areas (`companions/06-design-review/templates/detailed-design-outline.md`):
   - summary analysis of functional and non-functional requirements (specs, assumptions, alternatives analyzed, proposed solution),
   - functional systems design (process, external integrations, data model, data migration and transformation),
   - non-functional systems design (security, performance, scalability, testability, development efficiency),
   - development and deployment topology (tech stack, production and disaster recovery).
   Missing areas aren't automatically blockers: ask whether each is relevant for this ASR. Right-size, don't bureaucratize.
3. **Choose the mode.** Async (reviewer comments plus a go-ahead) or meeting (for significant concerns, cross-team impact, or security-critical work). For a meeting, propose a 45-minute agenda:
   - 5 min: purpose, ground rules (critique the design, not the designer; questions before opinions; decide today if possible)
   - 15 min: designer explains the intent and the design
   - 15 min: reviewers' questions, walking the checklist
   - 10 min: decision, conditions, owners, next steps
4. **Prepare reviewers.** Send the design and checklist (`templates/design-review-checklist.md`) at least one working day ahead. Ask each reviewer to note their top 3 concerns in advance.

   > 🆕 Beyond the book: before the session, the facilitator can ask an AI assistant to review the redacted design against the checklist and produce a list of gaps, risks and questions. Share it with the reviewers as one input among several, clearly labeled as AI-generated. Humans weigh it and decide.
5. **Run the checklist** in the session: requirements fit, alternatives, functional design, quality attributes, topology, testability and unit test approach, operational readiness (monitoring, rollback), security involvement, risks and technical debt.
6. **Decide.** One of:
   - **Approved**: go ahead.
   - **Approved with conditions**: go ahead, with specific changes or follow-ups (owner, due date, which sprint).
   - **Revisit**: specific questions to answer; schedule the follow-up now.
7. **Record technical debt** explicitly. If a non-functional attribute can't be fully met because of urgency, limited people or a hard deadline, write it down with an owner and a plan. The book: debt is acceptable when documented, but never an excuse to ship functional bugs.
8. **Set the deviation rule.** Agree what counts as a deviation (for example, a new library, a different integration pattern, a data model change) and that the implementer notifies the reviewer, who decides whether it needs another review.
9. **Log it** in `templates/design-review-decision-log.md`, and save the session notes to `context/drafts/YYYY-MM-DD-<feature>-design-review.md`. Link the decision to the story so it shows in sprint planning.

## Questions to ask
- Who designed it, and who are the reviewers (roles)? Who owns the final decision?
- Is this async or a meeting? Why?
- What's the sprint timing? When does implementation need the go-ahead?
- What are the reviewers' biggest concerns going in?
- Are there known trade-offs the team already wants to accept as technical debt?
- Any tension between the designer and a reviewer that needs handling?

## Output format
1. Design summary (intent in 3 sentences)
2. Readiness: four areas covered / not relevant / missing
3. Checklist results with findings (severity: blocker, condition, suggestion)
4. Decision: approved / approved with conditions / revisit
5. Conditions and follow-ups (owner, due, sprint)
6. Technical debt accepted (description, reason, owner, plan to repay)
7. Deviation rule
8. Next review date if any

## Quality check
- [ ] The designer presented their own design.
- [ ] Findings are about the design, with severity, not about the person.
- [ ] Every condition and debt item has an owner and a date.
- [ ] The decision is recorded and linked to the backlog item.
- [ ] Deviation handling is agreed.
- [ ] Security was involved for authentication, SSO or sensitive data.
- [ ] Any AI-generated review input was labeled and checked by humans.
- [ ] The review fit the sprint cadence and didn't stall the team without reason.
