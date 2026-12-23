---
description: Draft a SMART career development plan with a direct report, starting from their strengths self-assessment (Ch 1)
argument-hint: <role label, their career goal if known, or "use team-atlas">
---
Use the manager-ops-partner subagent with the `performance-and-career-plan` skill to draft a career development plan.

Person (role label) and what I know: $ARGUMENTS

Instructions:
1. Read `context/team-context.md` if it exists. If it doesn't, ask whether to use `context/examples/team-atlas.md`.
2. Follow Ch 1 "Performance Management → Mechanics": the person self-assesses their strengths and weaknesses first (`companions/01-software-development-manager/templates/strengths-self-assessment.md`), then I review it with them across Technical, People, Organization and Managerial skills and Career goals.
3. Draft SMART goals (Specific, Measurable, Achievable, Relevant, Time-bound) **in collaboration** with the person, with a balanced mix across categories, in `companions/01-software-development-manager/templates/career-development-plan.md`. Include review dates and a baseline section so changes keep their history.
4. Suggest what kind of recognition might motivate this person, using the reward and recognition menu, and say plainly that this is to confirm with them, not to assume.
5. Give me 3–5 questions to ask in the career conversation.
6. Save to `context/drafts/YYYY-MM-DD-career-plan-<role-label>.md`.

The plan belongs to the person as much as to me. Treat the draft as a conversation starter, not a verdict.
