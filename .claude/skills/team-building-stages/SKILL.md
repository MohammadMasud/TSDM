---
name: team-building-stages
description: Use when a software development manager is creating a new team, reshaping an existing one, or diagnosing team friction: turn a group into a team, define team goals, derive skills and composition, assess the Forming-Storming-Norming-Performing-Adjourning stage, shorten storming and norming, and set up team performance metrics and a team pulse. Grounded in TSDM Chapter 1, "Creating Team", "Building team", "Stages in Building a Team" and "Team performance".
---

# Team building stages

Book grounding: Chapter 1 › *Creating Team*, *Building team*, *Stages in Building a Team* and *Performance Management › Team performance*. Templates: `team-goals-and-composition.md`, `team-stage-assessment.md` and `team-performance-scorecard.md`.

## Steps
1. **Group or team?** Ask whether these people share a goal where one person's success or failure affects the group's outcome. If not, they are a *group* that shares resources and proximity. The first job is a shared goal.
2. **Define the team's goals.** Use the book's examples: build a new product, maintain or enhance an existing one, deliver a customer project, re-architect (say, monolith to microservices), or migrate (say, on-premise to cloud). Write the initial goal even if it may change, because it records the original intent.
3. **Derive skills, then composition.** In `team-goals-and-composition.md`, list the skills the goal needs (languages, UX, test automation, DevOps), then the roles and their counts. Use the book's reference composition as a starting point to compare against: Tech Lead 1, Full-Stack Engineers 3, SQA 2, BA 1, UX 1, DevOps 1, PM or Scrum Master 0.5, PO 1. Mark the gaps, the shared people and the bus-factor risks.
4. **Assess the stage.** Use `team-stage-assessment.md`, looking for observable signals of each stage:
   - **Forming**: polite, unclear roles.
   - **Storming**: friction, power struggles, challenges in public.
   - **Norming**: agreed ways of working.
   - **Performing**: autonomous, high trust, predictable delivery.
   - **Adjourning**: the team is ending or being reshaped.
   A team can slip back a stage. Departures, a new manager, or a new member all reset it partly.
5. **Shorten Storming and Norming.** The book's method is to point the team at **building working software** at once. Avoid analysis paralysis, even for a day, and don't set the team free for "cultural acclimation" without a concrete milestone. Help the user choose the next small, shippable milestone, and write down only the 3–5 working agreements that the current friction actually needs (for example, code review norms).
6. **Set team performance metrics** that fit the team's goals and culture, in `team-performance-scorecard.md`:
   - timeliness and quality of deliverables;
   - the team's brand value through **NPS** from its customers or users;
   - the number and severity of conflicts;
   - trust-based collaboration (knowledge sharing, problem solving, mutual support).
   Name the data source for each: one-on-ones, surveys or tools.
7. **Read the team as a system.** The book compares team performance to a vector. Positive attitudes add up roughly linearly, but one demotivated member can degrade the team's motivation exponentially. So aggregate one-on-ones into a **team pulse**, and act early on negative dynamics.
   - The book says to "quarantine" a bad apple immediately. Translate that into action: name the specific behavior and its impact, have a direct private conversation soon, protect the team from ongoing harm, and involve HR if it continues. Never informally exclude someone.
8. **Keep the motion.** Plan rewards and recognition for team accomplishments (see the `performance-and-career-plan` skill). Periodically review the team mix, and rejuvenate it by reshuffling internally or externally when it shows wear and tear.

> 🆕 Beyond the book: AI coding tools change team dynamics. Faster output can collide with reviewers' capacity and standards, as in Team Atlas's Priya–Tomás clash. Treat agreements on AI use (disclosure, test expectations, PR size) as Norming work.

## Questions to ask
- What outcome does this team own together, and how is it measured?
- What changed recently: new members, a departure, a new manager, a new goal?
- Where does the friction show up (reviews, planning, standups), and between which roles?
- What is the next piece of working software the team could ship within 2 weeks?

## Output format
1. Team goal statement (1–2 sentences).
2. Skills-to-composition table with gaps.
3. Stage assessment: the evidence per stage, the current stage, and the confidence level.
4. Three actions for the next 2 weeks, to move toward Performing.
5. Team performance scorecard (metric, target, source, cadence).

Save to `context/drafts/YYYY-MM-DD-team-stage-<topic>.md`.

## Quality check
- [ ] The stage call rests on observed behaviors, not labels for people.
- [ ] The actions include a concrete working-software milestone.
- [ ] The metrics cover delivery, customer view, conflict and trust.
- [ ] Any "bad apple" concern is framed as behavior plus impact plus a direct conversation, with HR if it persists.
- [ ] Hand-off suggested to `people-skills-sparring-partner` for conflict conversations.
