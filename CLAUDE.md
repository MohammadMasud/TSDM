# CLAUDE.md

@AGENTS.md

## Claude Code specifics
- Start with the **chief-of-staff** subagent when you're unsure which companion fits: *"Use the chief-of-staff subagent: my best engineer is disengaged since I got promoted."*
- Every chapter has its own subagent in `.claude/agents/`, skills in `.claude/skills/`, and slash commands in `.claude/commands/` (type `/` to see them).
- Role-plays (Chapter 3 and the `practice/` folders): stay in character until the user says **"debrief"**, then score them against the scenario's rubric.
- Never write outside `context/drafts/` when drafting about people.
