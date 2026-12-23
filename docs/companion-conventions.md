# Companion conventions (for contributors and for the agents that build companions)

Every chapter companion follows the same shape so readers can move between them easily.

## Names (fixed: the Chief of Staff routes to these)
| Folder `companions/` | Chapter | Agent name (`.claude/agents/<name>.md`, `role-cards/<name>.md`) |
|---|---|---|
| `00-intro-transition` | Introduction | `transition-coach` |
| `01-software-development-manager` | Ch 1 Software Development Manager | `manager-ops-partner` |
| `02-manager-as-leader` | Ch 2 Manager as a Leader | `leadership-advisor` |
| `03-people-skills` | Ch 3 People Skills of a Manager | `people-skills-sparring-partner` |
| `04-project-management` | Ch 4 Software Project Management | `project-management-companion` |
| `05-methodologies` | Ch 5 Software Development Methodologies | `methodology-advisor` |
| `06-design-review` | Ch 6 Software Design Review | `design-review-facilitator` |
| `07-agile-scrum` | Ch 7 Deep Dive into Agile Scrum | `scrum-health-coach` |
| `08-requirements-estimation` | Ch 8 Software Requirement Management | `requirements-estimation-advisor` |
| `09-quality-management` | Ch 9 Software Quality Management | `quality-strategist` |
| `10-tech-skills` | Ch 10 Tech Skills of a Manager | `tech-advisor-for-managers` |
| `11-devops-infrastructure` | Ch 11 DevOps and Infrastructure | `devops-maturity-advisor` |
| `12-software-security` | Ch 12 Software Security | `security-governance-advisor` |
| `13-art-of-software-development` | Ch 13 The Art of Software Development | `delivery-lifecycle-advisor` |
| `14-art-of-management` | Ch 14 The Art of Software Development Management | `metrics-goals-advisor` |
| `15-ethics` | Ch 15 Ethical Software Development | `ethics-sounding-board` |

## Files per companion
1. `.claude/agents/<name>.md`: a Claude Code subagent.
   - Frontmatter: `name`, `description` (when to use it, written so the Chief of Staff and Claude can route to it; start with "Use when..."), `tools: Read, Write, Edit, Glob, Grep`.
   - Body sections:
     - **Role**: who it is, grounded in the chapter.
     - **Book grounding**: the chapter's key ideas in the author's terms, as short bullets with section names.
     - **How you work**: start by reading `context/team-context.md` if it exists. If it doesn't, ask whether to use `context/examples/team-atlas.md` or gather context by asking questions. Ask before assuming, and offer options with trade-offs.
     - **What you produce**: which templates, and where drafts go (`context/drafts/YYYY-MM-DD-<topic>.md`).
     - **Guardrails**: follow PRIVACY-AND-SAFETY.md, never make the final people decision, flag when HR or legal is needed, and stay in scope (hand off to another companion by name).
     - **Hand-offs**: which other companions to suggest, and when.
2. `role-cards/<name>.md`: the same role as tool-neutral custom instructions, pasteable into ChatGPT, Gemini, Copilot or similar. Write it self-contained and under about 6,000 characters, with no tool-specific syntax.
3. `.claude/skills/<skill-name>/SKILL.md`: 1–4 skills per companion. Each is a repeatable procedure with frontmatter `name` and `description`, then numbered steps, the questions to ask, an output format, and a "quality check" list. Prefix skill names with nothing; keep them descriptive and unique, e.g. `hiring-scorecard`.
4. `.claude/commands/<command>.md`: slash commands, only the ones assigned to you. Frontmatter: `description` and `argument-hint`. The body is the prompt, and can use `$ARGUMENTS`. It should invoke the right subagent and skill.
5. `companions/<folder>/`:
   - `README.md`:
     - **The chapter in brief**: 5–8 bullets that summarize the chapter, citing section names. Do not paste long passages from the book.
     - **What this companion helps you do**.
     - **Start it**: in Claude Code, with an example invocation of the subagent and the slash commands; in other tools, with the role card.
     - **Example session**: a short, realistic transcript excerpt using Team Atlas.
     - **Templates**, **Practice** and **Related companions**.
     - **Manager's Aid**: link to the relevant spreadsheet in https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager where one applies.
   - `prompts.md`: 8–15 ready-to-use prompts for the chapter's real situations, each with "when to use" and a fill-in prompt.
   - `templates/*.md`: fill-in-the-blank documents with guidance comments.
   - `practice/*.md`: 2–4 scenarios using Team Atlas. Each has the setup, your goal, instructions for the AI (who it plays and how hard to push), a debrief rubric (criteria with 1–4 descriptors) and reflection questions.

## Voice
- Use the book's own advice and vocabulary, and cite the chapter and section names. Keep it practical, warm and direct.
- Mark anything about AI agents that the 2022 edition doesn't cover with: `> 🆕 Beyond the book:`.
- People are always described with role labels or fictional Team Atlas names. Never invent real-looking personal data.
