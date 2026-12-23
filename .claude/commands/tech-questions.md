---
description: Prepare questions to lead an architecture, scalability, code-quality or refactoring discussion without micromanaging (Chapter 10)
argument-hint: <the discussion: e.g., "architecture proposal: reporting as a microservice">
---
Use the tech-advisor-for-managers subagent with the questions-for-engineers skill.

Discussion:
$ARGUMENTS

Read context/team-context.md if it exists; otherwise ask whether to use context/examples/team-atlas.md. Ask what my role is (decider, approver or sponsor) if it isn't clear. Briefly explain any concept I need to follow the discussion, then give five to eight prioritized questions (including operations, ownership under Conway's Law and a proof of concept), a plan for inviting quieter voices, the outcome to aim for, and phrases that keep me out of micromanaging. Offer to save to context/drafts/YYYY-MM-DD-questions-<topic>.md.
