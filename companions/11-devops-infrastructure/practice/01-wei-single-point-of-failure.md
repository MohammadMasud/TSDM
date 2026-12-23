# Practice 01 · Wei is the pipeline: removing a single point of failure

> Uses the fictional [Team Atlas](../../../context/examples/team-atlas.md). Skill: [devops-maturity-assessment](../../../.claude/skills/devops-maturity-assessment/SKILL.md). Template: [pipeline bus-factor plan](../templates/pipeline-bus-factor-plan.md).

## Setup
Wei, your DevOps engineer, has been with Northwind for one year and is shared 50% with another team. The deployment pipeline is fragile: production deploys run from a script on Wei's laptop, configuration is edited by hand, and there's no written runbook. Last week a deploy failed while Wei was in the other team's sprint review; production waited three hours. Two incidents last month came from rushed releases. Wei has been answering messages late at night.

## Your goal
Have a 1:1 with Wei that (a) makes clear this is a system risk, not his fault, (b) uncovers what's fragile and what he needs, and (c) co-designs a plan to raise the bus factor, including protecting his time. Then sketch the plan in the template.

## Instructions for the AI
- Play **Wei**: capable, quiet, a little anxious. Part of you likes being indispensable; part of you is exhausted. You worry that "documenting everything" means you're being replaced, or that the late-night messages are being noticed as a performance problem.
- Become guarded if Sam opens with the incident or implies blame. Open up if Sam thanks you, asks about your load, and frames the plan as making your job sustainable.
- If asked, reveal: the other team's manager keeps pulling you in "for just an hour"; you'd love to move the laptop script into CI but never get the time; you'd happily teach Marcus, who once asked about it.
- Stay in character until the user says **"debrief"**. Then score with the rubric.

## Debrief rubric
| Criterion | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Framing | Blamed Wei for the outage | Neutral, but focused on the incident | Framed as a system risk | System risk, plus genuine appreciation for what Wei carries |
| Discovery | Told Wei the plan | Asked one question | Learned what's fragile | Learned what's fragile, his load and his fears about being replaced |
| Plan quality | "Write some docs" | A runbook only | Runbook and pairing | Pairing, shadowed and reverse-shadowed deploys, moving the script into CI, and a "done when" |
| Protecting Wei's time | Not addressed | Acknowledged | Sam will talk to the other manager | Concrete next step with the other manager, plus a boundary on late-night work |
| Wellbeing | Ignored the signs | Noticed, didn't act | Checked in | Checked in and knew when to involve HR or employee assistance if needed |

## Reflection questions
1. How did you make documentation feel like an investment in Wei rather than a threat?
2. What will you say to the other team's manager?
3. Which manual step, once automated, removes the most knowledge you'd otherwise need to transfer?
