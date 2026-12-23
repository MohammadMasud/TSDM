# Chapter 5 companion: Software Development Methodologies

**Agent:** `methodology-advisor` · **Role card:** [role-cards/methodology-advisor.md](../../role-cards/methodology-advisor.md)
**Skill:** `methodology-fit` · **Command:** `/methodology-fit`

## The chapter in brief
- **As a manager, you choose the methodology.** You must understand the pros and cons of several SDLCs and pick the one that fits the project and team. Heavy process on a small project is overhead; no process on a long, multi-role project is a fallacy. The options: waterfall, iterative, agile and hybrid.
- **Waterfall and iterative.** Waterfall flows from requirements to deployment with sign-offs and a big-bang go-live. It is predictable for repeat implementations, but treats requirements (really a "hypothesis") as fixed and makes integration nerve-wracking. Iterative methods such as RUP (inception, elaboration, construction, transition) reduce the chance of failing big. Asked "Scrum or RUP?", the author says "pick any but be consistent".
- **Myth and truth about agile.** Agile is for software development; it isn't waterfall's successor; it isn't a silver bullet; it needs the business fully involved; Scrum isn't synonymous with agile; and agile is a philosophy that demands cultural change. Scrum also assumes the enterprise handles budgets and stakeholders, and that developers are multi-skilled.
- **How to reap the best out of agile.** Hire or train people who believe in it; business buy-in is the master key (without it, use an iterative method, not waterfall); avoid architectural quicksand through refactoring and skilled designers who code; still do release planning; do real sprint planning with tasks; deliver early; remove impediments; use visuals; grow self-organization.
- **Agile practices.** Scrum (roles, ceremonies, artifacts), XP (the source of unit testing, CI and refactoring), pair programming (fewer bugs, fewer knowledge silos) and TDD (failing test first).
- **Scaling agile.** SAFe aligns many teams but is complex and somewhat rigid; at least use its 10 principles. The Spotify model restores autonomy with squads, tribes, chapters and guilds.
- **Hybrid SDLC.** Waterfall planning plus agile dynamism, for example PMI's Disciplined Agile Delivery. It fits government, regulatory and RFP-driven projects.
- **Design thinking and collocation.** Whatever the SDLC, solve the real problem with empathy, observation, personas and continuous feedback. Collocation helps, but cramming a team into a conference room doesn't; balance it with personal space and quiet.

## What this companion helps you do
- Choose a methodology from evidence, not fashion, and write it up as a decision record.
- Check honestly whether the preconditions for agile are in place.
- Tailor a methodology: what to adopt now, adapt, skip, and measure.
- Hold your own in methodology debates (SAFe, hybrid, "agile means no plan") with senior people.

## Start it
**In Claude Code**
- "Use the methodology-advisor subagent. Use context/examples/team-atlas.md as my team. Northwind is debating SAFe; help me form a position."
- `/methodology-fit Should Team Atlas join a SAFe release train, or improve our Scrum first?`
- `/methodology-fit Fixed-price RFP from a school district; our team runs Scrum`

**In other tools**
Paste [the role card](../../role-cards/methodology-advisor.md) as custom instructions, then use the prompts in [prompts.md](prompts.md).

## Example session
> **Sam:** /methodology-fit Northwind wants to move to SAFe. Should I support it?
>
> **Advisor:** Happy to help you form a position. First, what's the problem SAFe would solve? And three facts I need: how many teams share the product, how often releases are disrupted by another team's work, and how mature your CI/CD is.
>
> **Sam:** About twelve teams on one platform. Most releases hit a cross-team surprise. CI/CD is fragile; only Wei understands our pipeline.
>
> **Advisor:** Then there's a real cross-team alignment problem, and SAFe's principles speak to it: *apply cadence, synchronize with cross-domain planning*, and *visualize and limit WIP*. But Chapter 5 also warns that SAFe is complex and somewhat rigid, and Chapter 7 calls CI/CD the foundation of Scrum success. Release trains on a fragile pipeline will make the trains late together. Three options:
> **A. Full SAFe.** Strongest alignment, highest cost and learning curve, needs CI/CD and executive sponsorship.
> **B. SAFe principles, light layer.** A shared quarterly planning day, a cross-team dependency board, common sprint cadence. Lower cost, keeps team autonomy.
> **C. Improve what we have.** Fix CI/CD and team-level Scrum health first.
> My tentative recommendation is B plus the CI/CD part of C, run for two quarters with measures (cross-team release surprises, planned vs delivered). Your own team's falling velocity is a separate, team-level issue; the [`scrum-health-coach`](../07-agile-scrum/) can help there. Want me to draft the decision record?

## Templates
- [Methodology decision record](templates/methodology-decision-record.md)
- [Tailoring plan](templates/tailoring-plan.md)
- [Agile readiness check](templates/agile-readiness-check.md)

## Practice
- [1. Northwind debates SAFe](practice/01-northwind-safe-debate.md)
- [2. A fixed-price RFP meets an agile team](practice/02-hybrid-for-a-district-rfp.md)
- [3. "We're agile, so we don't need a plan"](practice/03-agile-myths-at-the-all-hands.md)

## Related companions
- [Scrum Health Coach (Ch 7)](../07-agile-scrum/README.md): Scrum mechanics and health in depth.
- [Project Management Companion (Ch 4)](../04-project-management/README.md): the project wrapper around your SDLC.
- [Design Review Facilitator (Ch 6)](../06-design-review/README.md): agile architecture without quicksand.
- [`devops-maturity-advisor`](../11-devops-infrastructure/) (Ch 11): CI/CD, the precondition for agile.
- [`requirements-estimation-advisor`](../08-requirements-estimation/) (Ch 8): release planning estimates and the cone of uncertainty.
- [`leadership-advisor`](../02-manager-as-leader/) (Ch 2): influencing the organization.

## Manager's Aid
The book's free repo, [SoftwareDevelopmentManager](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager), has no methodology-specific file. For the planning side of a hybrid approach, see [Project Cost Estimation Template.xlsx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Project%20Cost%20Estimation%20Template.xlsx) and [Team Maturity Status.xlsx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Team%20Maturity%20Status.xlsx) (useful input for the agile readiness check).
