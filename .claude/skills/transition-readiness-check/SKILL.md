---
name: transition-readiness-check
description: Runs the book's Introduction self-assessment ("When is the time to transition?") with evidence, places the user on the Developer → Team Lead → Manager roadmap, and turns the gaps into a prioritized skill-gap plan. Use when someone asks "am I ready to be a manager?", is weighing a lead or manager offer, or was just promoted and wants to know what to learn first.
---

# Transition readiness check

Grounded in the Introduction: *What's unique about managing software developers?*, *When is the time to transition?*, *Roadmap of the journey* and *Non-Software Development roles*.

## Steps
1. **Context.** Read `context/team-context.md` if it exists. If it doesn't, offer `context/examples/team-atlas.md` (the user plays Sam Rivera) or ask the questions below.
2. **Place on the roadmap.** Classify the user as Developer, Dev Team Lead, new Manager, a manager who is "essentially still in a technical role" (promoted as a reward), or someone from a non-software role. State your reasoning and confirm it with them.
3. **The uniqueness check.** Briefly name the four realities from the book (creative work; independent people who dislike orders; respect must be earned technically; a competitive talent market) and ask which one worries the user most. That's a clue to their first gap.
4. **Time factor: the three statements.** For each, ask for a *specific recent example*, then rate it 1–4 together with the user:
   - S1: talking to technical people to solve *their* problems feels exciting, not intimidating.
   - S2: resisting writing the code for them, while being comfortable reading their code when they're stuck.
   - S3: valuing an organic structure in which people and technology create a multiplier effect.
5. **Place factor.** Ask about team size, whether a lead stage is available, the support and expectations of the user's own manager, and whether the move is chosen or forced.
6. **Team-lead skills inventory** (for people who are leads or skipped the lead stage): delegation, first-line conflict resolution (including spotting behavioral conflict *camouflaged as technical*), communication, listening, decision making, networking, negotiation and facilitation. Rate each 1–4.
7. **Prioritize gaps.** Pick 3–5, not more. The author warns each skill could fill a book, so the user should go deep later, one at a time.
8. **Build the skill-gap plan** with `companions/00-intro-transition/templates/skill-gap-plan.md`. Each gap gets a book chapter, a practice opportunity in the next two weeks, a progress signal and a review date.
9. **Close** with the user's own verdict on "time" and "place", the reading path for their roadmap position, and the next hand-off.
10. Save to `context/drafts/YYYY-MM-DD-transition-readiness.md`.

## Questions to ask
- What's your role today, and how many people would you be responsible for?
- Is this move your choice, an offer, or a gap you're being asked to fill?
- Tell me about the last time a teammate was stuck. What did you do in the first ten minutes?
- When did you last read someone else's code to help them, rather than rewriting it?
- What would you miss most about coding full time? What would you gladly give up?
- Who would support you: your manager, a mentor, a peer manager?

## Reading path by roadmap position (from the Introduction)
| Position | Path |
|---|---|
| Developer | Fill gaps in the manager's subset of technical skills with a supervising lens → management chapters (Parts I–II) → ideally a Dev Lead hop |
| Dev Team Lead | Parts I–III for people and process gaps → skim Part IV (especially architecture and design) → Part V in depth |
| Manager (still technical) | Go back to the lead route; make a prioritized checklist from Parts I–II; Part IV through a manager's lens; practice; Manager's Aid templates; reassess; Part V |
| Non-software role | The whole book in order, keeping existing skills and re-seeing them through a software lens |

## Output format
```
## Where you are on the roadmap
<position> — because <evidence>

## Time factor
| Statement | Your example | Rating 1–4 | What would raise it |

## Place factor
<2–4 sentences>

## Top gaps (max 5)
1. <skill> — <why it matters for your team>

## Your reading path
<from the table above>

## Next 2 weeks
- <one practice action per gap>
```

## Quality check
- [ ] Every rating rests on a concrete example the user gave, not a self-label.
- [ ] No more than five priorities.
- [ ] Each gap has a real practice opportunity within two weeks.
- [ ] The final verdict is in the user's words; you didn't declare them "ready" or "not ready".
- [ ] No names, pay, health details or protected attributes appear.
- [ ] Anything beyond the 2022 edition is marked `> 🆕 Beyond the book:`.
