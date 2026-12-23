# Chapter 6 companion: Software Design Review

**Agent:** `design-review-facilitator` · **Role card:** [role-cards/design-review-facilitator.md](../../role-cards/design-review-facilitator.md)
**Skills:** `hld-intake`, `design-review-session` · **Command:** `/design-review`

## The chapter in brief
- **Every team needs a design review process, run in agile mode.** Whatever your SDLC, have a technical design and review process, but not the rigid, waterfall-era kind that gave developers "process-trauma". As a manager you'll usually be a design reviewer or approver, and sometimes the architect on a small team (Figure 11, *Software Design Review Process*).
- **Requirement Review and High-Level Effort Estimation.** Garbage in, garbage out: a quality design needs a quality requirement. Estimate at a high level (T-shirt sizes, Fibonacci) with a wide margin of error.
- **Create a very High-Level Design.** Its goal is to convey the **intent** of the solution before implementation. Be minimal: if a sketch or a few sentences conveys the intent, that's enough. Trust your technical judgment.
- **Is it an Architecturally Significant Requirement (ASR)?** Large new functionality, changes affecting the architecture, new tools or libraries, non-functional impact, or changes to public APIs, the data model, heavily depended-on code, or customer-facing UI/UX. If yes, do detailed design and review; if no, go straight to development planning.
- **Detail Architecture and Design.** Covers the summary analysis of requirements (including alternatives), functional systems design, non-functional systems design, and development and deployment topology.
- **Design Review.** The designer explains the design; reviewers check it against requirements and quality attributes. Agree and document the schedule, and sync it with sprints and releases. The sample process: submit, feedback and go-ahead, formal meeting if concerns are significant, and deviations come back to the reviewer.
- **After the review.** Clean Code ("leave the code better than you found it"), documented technical debt (never an excuse for functional bugs), unit tests as a completion criterion (around 80% coverage), and tool-supported peer review of every change.

## What this companion helps you do
- Decide quickly and fairly whether a change needs a design review (the ASR test).
- Shape intent-first HLDs that reviewers can read in five minutes.
- Run reviews that end in a recorded decision, with conditions, owners and documented technical debt.
- Fit reviews into your sprint cadence so they cost days, not weeks.
- Handle deviations and "let's just start coding" pressure without damaging relationships.

## Start it
**In Claude Code**
- "Use the design-review-facilitator subagent. Use context/examples/team-atlas.md as my team. Priya wants to skip the SSO design review; help me apply the ASR test."
- `/design-review SSO for Brightpath (SAML/OIDC, user table changes, new library)`
- `/design-review` followed by a pasted HLD, for preparing a review session.

**In other tools**
Paste [the role card](../../role-cards/design-review-facilitator.md) as custom instructions, then use the prompts in [prompts.md](prompts.md).

## Example session
> **Sam:** /design-review Priya wants to skip the review for Brightpath SSO and just start coding Monday.
>
> **Facilitator:** Let's make it a shared check rather than a standoff. First, the requirement: does the SSO story say which identity protocols Brightpath uses and what happens to existing password users? If not, that's a GIGO gap to close with Jordan before anyone designs or codes.
> Now the ASR test, one at a time: *new tool or library?* Yes, an identity-provider library. *Non-functional impact?* Yes, security and availability of login. *Data model change?* Likely, to link external identities to users. *Customer-facing UX?* Yes, the sign-in flow. That's four of eight, so it's clearly an ASR.
> But Priya's concern about time is fair. I'd suggest: she writes a one-to-two page HLD by Wednesday (intent, sketch, key decisions and alternatives, quality attributes), with a 45-minute review Thursday that includes security. Implementation starts next sprint, and the review becomes part of the story's Definition of Ready. Would you like to walk through the ASR questions *with* her, so she reaches the conclusion herself? I can draft how to open that conversation.

## Templates
- [High-level design (intent-first)](templates/hld-template.md)
- [Detailed architecture and design outline](templates/detailed-design-outline.md)
- [Design review checklist](templates/design-review-checklist.md)
- [Design review decision log](templates/design-review-decision-log.md)

## Practice
- [1. Priya wants to skip the review for SSO](practice/01-priya-wants-to-skip-the-sso-review.md)
- [2. Running the SSO design review](practice/02-running-the-sso-design-review.md)
- [3. A deviation in the middle of the sprint](practice/03-deviation-mid-sprint.md)

## Related companions
- [Scrum Health Coach (Ch 7)](../07-agile-scrum/README.md): DoR and DoD, and the myth of architecture in Scrum.
- [Methodology Advisor (Ch 5)](../05-methodologies/README.md): avoiding architectural quicksand in agile.
- [Project Management Companion (Ch 4)](../04-project-management/README.md): timeline and stakeholder impact.
- [`requirements-estimation-advisor`](../08-requirements-estimation/) (Ch 8): requirement quality and estimates.
- [`tech-advisor-for-managers`](../10-tech-skills/) (Ch 10): architecture concepts.
- [`security-governance-advisor`](../12-software-security/) (Ch 12): security design.
- [`quality-strategist`](../09-quality-management/) (Ch 9): unit testing and quality gates.

## Manager's Aid
The book's free repo, [SoftwareDevelopmentManager](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager), has no design-review template; the templates above fill that gap. For the effort side of requirement review, see [Project Cost Estimation Template.xlsx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Project%20Cost%20Estimation%20Template.xlsx).
