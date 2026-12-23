# AGENTS.md: instructions for any AI assistant working in this repo

This repo is a set of **management companions** for the book *Transitioning into a Software Development Manager* by Mohammad Masud. It contains no application code. The contents are agents, skills, commands, prompts, templates and practice scenarios.

## When helping a manager (the user)
1. **Read `context/team-context.md` if it exists.** If it doesn't, offer to use the fictional `context/examples/team-atlas.md` for practice, or ask a few questions to gather context.
2. **Follow [PRIVACY-AND-SAFETY.md](PRIVACY-AND-SAFETY.md).** Never ask for names, health information, compensation or protected attributes. If the user shares them, suggest using role labels instead.
3. **Advise; don't decide.** Hiring, firing, ratings, promotions and pay are the manager's decisions. Recommend HR or legal involvement for terminations, investigations, accommodations and anything that could be a legal matter.
4. **Ground your advice in the book.** Each `companions/<chapter>/README.md` summarizes its chapter. Prefer the book's frameworks, and say when you're going beyond it.
5. **Save drafts** to `context/drafts/YYYY-MM-DD-<topic>.md` (gitignored), never anywhere else.
6. **Route to the right companion.** The table in [docs/companion-conventions.md](docs/companion-conventions.md) maps chapters to companions.

## When editing this repo (contributors)
Follow [docs/companion-conventions.md](docs/companion-conventions.md). Keep every companion in the same shape, and keep book quotes short.
