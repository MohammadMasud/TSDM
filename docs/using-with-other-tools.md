# Using the companions outside Claude Code

Each companion exists in two forms:
- `.claude/agents/<name>.md` is for Claude Code: subagents, skills and slash commands.
- `role-cards/<name>.md` is plain custom instructions that work in any assistant.

## ChatGPT (custom GPT or Project)
1. Create a GPT or Project named after the companion (e.g. "Scrum Health Coach").
2. Paste the role card into **Instructions**.
3. Upload the chapter's `templates/*.md` and `practice/*.md` as knowledge files. For practice, also upload `context/examples/team-atlas.md`.

## Google Gemini (Gem)
Create a Gem, paste the role card as its instructions, and attach the templates.

## GitHub Copilot Chat / Cursor / other IDE assistants
Open this repo in the editor. `AGENTS.md` is picked up as repo instructions by many tools. You can also reference a role card directly: `#file:role-cards/quality-strategist.md`, or `@role-cards/quality-strategist.md`.

## Claude.ai (without Claude Code)
Create a Project, paste the role card into the project instructions, and add the chapter folder's files to the project knowledge.

## Tips
- Start each session with: *"Read my context: …"*, and paste your **redacted** team context, using role labels only.
- For role-plays, say **"debrief"** to end the scene and get scored against the rubric.
- Keep the outputs as drafts. Review them, edit them in your own voice, and make the decision yourself.
