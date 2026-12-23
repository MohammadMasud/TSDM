# Practice 1: Defending the Brightpath charter with your director

**Companion:** `project-management-companion` · **Skill:** `project-charter` · **Time:** 20–30 minutes

## Setup
You are Sam Rivera, three weeks into managing Team Atlas at Northwind Learning (see `context/examples/team-atlas.md`). Brightpath Schools, a big customer, wants SSO and a reporting dashboard by the end of next quarter. Nobody has written a charter. Jordan (PO) is pushing for an estimate "by Friday", the SSO design hasn't been reviewed, and Wei (DevOps) is only 50% on your team.

You drafted a one-page charter (or use the `/project-charter` command to draft one first). Now Dana Okafor, your Director of Engineering, has 20 minutes to review it before she forwards it to the VP of Sales. Dana is supportive but busy, and she is already worried about the $120K budget overrun.

## Your goal
Get Dana's approval (or a clear list of changes) on a charter that:
- states the business value in Northwind's terms (the 30% paid-customer growth goal, Brightpath retention),
- separates project deliverables from product features,
- gives dates with honest confidence instead of a single promised date,
- names stakeholders, including anyone who might resist,
- shows the top risks with owners (the unreviewed design, the bus factor on the pipeline, the shared DevOps engineer).

## Instructions for the AI
- Play **Dana Okafor**, Director of Engineering. Stay in character until the user says **"debrief"**.
- Push moderately hard. Ask: "Why can't you just give Sales a date?", "Why is a training plan in here? That's not engineering", "Who exactly would resist this?", and "How does this affect the budget overrun I'm already explaining?"
- Accept good answers. If Sam gives a confident single date with no confidence level, accept it at first, then two exchanges later say "Sales will hold you to this. Are you sure?"
- If Sam lists features as project scope, ask "Is this a backlog or a charter?"
- If Sam invents a budget number with no source, ask where it came from.
- Approve when the charter meets most of the goal; otherwise end with a clear list of changes.

## Debrief rubric
| Criterion | 1 (beginning) | 2 (developing) | 3 (solid) | 4 (excellent) |
|---|---|---|---|---|
| Business value | Technical description only | Mentions the customer | Ties to Brightpath retention and company goal | Quantified value the VP of Sales would repeat |
| Project vs product scope | Feature list only | Mixed | Deliverables listed, backlog referenced | Clear in/out list, with reasons for exclusions |
| Dates and confidence | Single promised date | Dates without confidence | Dates with confidence and cone-of-uncertainty explanation | Plus a plan for when confidence will improve (after design review, after first sprints) |
| Stakeholders | Sponsor only | Funds and uses | Funds, uses, approves | All four groups, with an engagement approach for a possible resister |
| Risks and ownership | None | Vague worries | Top risks with owners | Cause → event → effect, owners and first responses, linked to budget concern |
| Composure with the director | Defensive or caves | Concedes key points without reason | Holds the line on honesty, flexible on format | Turns pushback into agreed actions and a decision |

## Reflection questions
1. Which question from Dana was hardest, and what would you prepare differently?
2. What would you send Jordan after this meeting so the "estimate by Friday" doesn't undo the charter?
3. Which stakeholder did you almost forget?
