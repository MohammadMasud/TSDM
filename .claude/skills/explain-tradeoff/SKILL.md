---
name: explain-tradeoff
description: Turn a technical decision (architecture style, scalability technique, build vs reuse, refactor vs rewrite, paying down technical debt) into a plain-language trade-off brief that a director, product owner or customer can decide on, grounded in Chapter 10 concepts and total cost of ownership.
---

# Explain a technical trade-off

Use this when you need a decision, budget or patience from someone who doesn't read code: "Why do we need two sprints of refactoring?", "Should reporting be a microservice?", "Why can't we just add a cache?" Your job is to make the trade-off visible, not to win the argument.

## Steps
1. **Name the decision and the decider.** One sentence: "Should we <option A> or <option B> for <goal>?" Who decides, and by when?
2. **Get the facts from the engineers first.** Don't explain a trade-off you heard secondhand. Ask the proposer for the options, the reasons, and what would change their mind (use the `questions-for-engineers` skill).
3. **Translate each option into business terms.** For each: what it enables (speed, scale, reliability, flexibility), what it costs now (time, people, money), what it costs over time (operations, skills, maintenance: the Chapter 8 total-cost-of-ownership lens), and what risk it carries.
4. **Use one good analogy, at most.** The book offers some: refactoring is renovating an old building to the new building code; cloud vs on-premises is eating out vs cooking at home; leasing vs buying a car. Analogies explain; they don't prove.
5. **Show what changes the answer.** "If Brightpath's data volume stays under X, the simple option is fine; if it triples, we'll need Y." Decision-makers trust you more when you show the conditions.
6. **Recommend, and say who agrees.** Give the team's recommendation (and dissent, if any), the reversibility of the decision, and the cheapest way to reduce uncertainty (a spike, proof of concept or prototype, as Chapter 10's system design steps advise).
7. **Ask for the decision.** Be explicit about what you need and by when.

## Plain-language starters for common Chapter 10 topics
- **Microservices vs a well-structured monolith:** independent deployment and scaling per service, in exchange for more moving parts to run, monitor and secure, plus a team structure to match (Conway's Law).
- **Caching:** faster reads and less database load, in exchange for the risk of showing slightly old data and one more component to manage.
- **Asynchronous design / messaging:** handles bursts without making users wait, in exchange for harder debugging and "eventually done" instead of "done now".
- **Sharding:** lets the database grow past one machine, in exchange for major complexity. Use the database vendor's support; never build your own.
- **Eventual consistency:** global scale and availability, in exchange for a reader sometimes seeing stale data for a short time.
- **Refactoring / paying technical debt:** future features get cheaper and safer, in exchange for little visible new functionality now. Skipping it makes the code "rot faster".
- **Reusing an enterprise platform vs building:** fast start, in exchange for possibly hitting its limits later (Chapter 13 advises designing so it can be decoupled).

## Output format
Fill `companions/10-tech-skills/templates/tradeoff-brief.md` and save it as `context/drafts/YYYY-MM-DD-tradeoff-<topic>.md`: decision and decider; options in a table (enables / costs now / costs over time / risks); what would change the answer; recommendation with team view and reversibility; the next step to reduce uncertainty; the ask.

## Quality check
- [ ] The facts came from the engineers who own the design.
- [ ] Each option shows both short-term and long-term cost.
- [ ] No jargon survives without a plain-language explanation.
- [ ] At most one analogy, and it isn't used as proof.
- [ ] Conditions that would change the answer are stated.
- [ ] The decision is clearly requested, with a date.
- [ ] Dissenting engineering views are represented fairly.
