# TSDM Companion: AI management companions for *Transitioning into a Software Development Manager*

This repository goes with **Transitioning into a Software Development Manager** by Mohammad Masud.
Every chapter of the book has an **AI companion**: an agent with a clear management role that helps you **apply the chapter to your real team**, or **rehearse it safely** with a fictional one first.

There is **no code** to write here. You get agents, skills, slash commands, ready-made prompts, fill-in templates and role-play practice.

> The book teaches the frameworks. The companions help you use them on Monday morning.

## The companions

| Ch | Topic | Companion | Folder |
|---|---|---|---|
| Intro | Is it time to transition? What's the roadmap? | **Transition Coach** | [`00-intro-transition`](companions/00-intro-transition/) |
| 1 | Hiring, budgeting, team building, performance, firing | **Manager Ops Partner** | [`01-software-development-manager`](companions/01-software-development-manager/) |
| 2 | Technology and strategic leadership | **Leadership Advisor** | [`02-manager-as-leader`](companions/02-manager-as-leader/) |
| 3 | Feedback, conflict, negotiation, delegation, coaching, meetings, remote work | **People-Skills Sparring Partner** (role-play) | [`03-people-skills`](companions/03-people-skills/) |
| 4 | Project initiation to closure | **Project Management Companion** | [`04-project-management`](companions/04-project-management/) |
| 5 | Waterfall, agile, SAFe, Spotify, hybrid | **Methodology Advisor** | [`05-methodologies`](companions/05-methodologies/) |
| 6 | High-level design and design review | **Design Review Facilitator** | [`06-design-review`](companions/06-design-review/) |
| 7 | Scrum, seen from the manager's seat | **Scrum Health Coach** | [`07-agile-scrum`](companions/07-agile-scrum/) |
| 8 | Requirements, triangulation, estimation | **Requirements and Estimation Advisor** | [`08-requirements-estimation`](companions/08-requirements-estimation/) |
| 9 | Test strategy, alternative testing strategies, SCI | **Quality Strategist** | [`09-quality-management`](companions/09-quality-management/) |
| 10 | Architecture, SOLID, system design, for managers | **Tech Advisor for Managers** | [`10-tech-skills`](companions/10-tech-skills/) |
| 11 | CI/CD, cloud, DevOps | **DevOps Maturity Advisor** | [`11-devops-infrastructure`](companions/11-devops-infrastructure/) |
| 12 | Secure SDLC governance | **Security Governance Advisor** | [`12-software-security`](companions/12-software-security/) |
| 13 | The delivery lifecycle, end to end | **Delivery Lifecycle Advisor** | [`13-art-of-software-development`](companions/13-art-of-software-development/) |
| 14 | Trust, metrics, goals, focus time, team knowledge | **Metrics and Goals Advisor** | [`14-art-of-management`](companions/14-art-of-management/) |
| 15 | Ethics | **Ethics Sounding Board** | [`15-ethics`](companions/15-ethics/) |
| — | *Not sure where to start?* | **Chief of Staff** (routes you) | [`.claude/agents/chief-of-staff.md`](.claude/agents/chief-of-staff.md) |

## Quick start

### With Claude Code (recommended)
```bash
git clone <this repo> && cd tsdm-companion
claude
```
Then try:
- `/ask My best engineer has been distant since I got promoted over her.` The Chief of Staff triages and routes the question.
- `/role-play Priya` rehearses a hard conversation (Chapter 3).
- `/one-on-one-prep`, `/weekly-status`, `/hiring-scorecard`, `/design-review`, `/retro`, `/decision-record`… Type `/` to see them all.
- Or call a companion directly: *"Use the manager-ops-partner subagent to design our backend hiring loop."*

### With ChatGPT, Gemini, Copilot or any other assistant
Open [`role-cards/`](role-cards/) and paste a companion's card into a custom GPT, a Gem, or your assistant's custom instructions. Use the chapter's `prompts.md` and `templates/` alongside it. See [docs/using-with-other-tools.md](docs/using-with-other-tools.md).

### Give it your context, or practice first
- **Real team:** `cp context/team-context.template.md context/team-context.md` and fill it in **with role labels, not names**. The `context/` folder is gitignored.
- **Practice:** every companion can use **Team Atlas** ([`context/examples/team-atlas.md`](context/examples/team-atlas.md)), a fictional team with realistic problems. In it, you're a manager promoted three weeks ago over a peer who wanted the job, with a falling velocity, a budget overrun and a hire to make.

## Read this first: privacy and safety
Management involves real people. Read [PRIVACY-AND-SAFETY.md](PRIVACY-AND-SAFETY.md). The short version: no names, health information, pay or protected attributes in prompts. The companions advise and draft, and **you** make the people decisions, with HR and legal involved where needed.

## How it's organized
```
.claude/agents/      one subagent per chapter + chief-of-staff
.claude/skills/      repeatable procedures (hiring scorecard, RAID log, SCI review, …)
.claude/commands/    slash commands
role-cards/          the same companions as tool-neutral custom instructions
companions/NN-*/     per chapter: README (chapter in brief), prompts.md, templates/, practice/
context/             your private context (gitignored) + the fictional Team Atlas
```

## Related
- **The Manager's Aid** spreadsheets the book refers to (capacity planning, cost estimation, 9-box, team maturity, weekly status): https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager
- **TPSD companion**: hands-on projects for the developer book, *Transitioning into Professional Software Development (AI Edition)*. Its estimation and quality calculators complement Chapters 8–9 here.

> 🆕 **Beyond the book.** The 2022 edition predates today's AI assistants. Material about working with AI agents is marked "Beyond the book" throughout.

## License
The content is under the MIT License (see [LICENSE](LICENSE)). The book text is copyright © 2022 Mohammad Masud and is not included.
