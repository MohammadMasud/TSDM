# Prompts: Chapter 7, Deep Dive into Agile Scrum

Use with the `scrum-health-coach` subagent in Claude Code, or the [role card](../../role-cards/scrum-health-coach.md) in any assistant. Replace `<...>`. Describe people by role; never use velocity to judge individuals.

## 1. Read a velocity trend
**When to use:** velocity is dropping or erratic and someone wants answers.
```
Our velocity for the last sprints: <numbers>. Capacity changes: <holidays, people shared, joiners, leavers>. Help me read the trend (average, last-3 average, discontinuities) and list the questions I should ask before concluding anything.
```

## 2. Run a full Scrum health check
**When to use:** Scrum feels like ritual, or sprints keep failing.
```
Run a Scrum health check on my team. Ask me for the data you need, score the scorecard (roles, artifacts, events, prerequisites) with evidence, flag anti-patterns using the book's litmus tests, build a symptom → cause chain, and propose no more than 3 experiments.
```

## 3. Answer "let's set a velocity target"
**When to use:** your director or a stakeholder wants a velocity goal.
```
My director wants to set a velocity target of <n>. Help me explain, respectfully and briefly, why velocity targets backfire, and offer 3 better measures of delivery health I can report instead.
```

## 4. Coach a PO who adds work mid-sprint
**When to use:** the sprint backlog keeps growing after planning.
```
Our PO adds work mid-sprint (<how often, example>). Help me prepare a one-on-one that treats the PO as a partner, explains sprint sovereignty in terms of outcomes, and agrees the book's exception rule (developers agree, PO trades off committed work). Include how to handle the current request.
```

## 5. Fix sprint planning that doesn't produce tasks
**When to use:** stories go into the sprint as single "implement X" items.
```
Our sprint planning ends with stories but few tasks, and many tasks get created mid-sprint (~<x>%). Using the book's task guidance (≤ 4h desirable, > 8h split, 80% in planning, slice by layer, technology or component), help me redesign our planning session.
```

## 6. Write our Definition of Ready
**When to use:** stories arrive half-baked, or the PO and team argue about readiness.
```
Help me run a 30-minute session for the team to write our Definition of Ready, starting from the book's clauses (refined and sized by the team, no open impediment, INVEST). Give me the agenda and questions, and a draft to react to.
```

## 7. Write our Definition of Done
**When to use:** "done" means different things to different people, or quality is slipping.
```
Help the team agree a Definition of Done, starting from the book's examples (tested and working in QA, all tasks peer-reviewed). Suggest additions for our context: <CI/CD state, testing gaps, AI tools in use>.
```

## 8. Fix the daily scrum
**When to use:** standups run long and feel like status reports to the manager.
```
Our daily scrum takes <n> minutes and feels like status reporting to me. Help me (and the SM) bring it back to its purpose: daily planning, individual ownership, transparency, blockers within hours. What should I as the manager stop doing?
```

## 9. Make the sprint review matter
**When to use:** the demo is empty, or is the PO's first look at stories.
```
Our sprint review is <describe>. Help me redesign it so stakeholders attend, the PO shows the team's achievements toward the product vision, and stories are closed before the demo.
```

## 10. Plan a retrospective
**When to use:** before any retro.
```
Plan a <60>-minute retro for <sprint>. What happened: <...>. Mood: <...>. Remote members: <...>. Last retro's actions: <...>. Choose a format, write a timed agenda and prompts, and make sure we end with the top 3 voted experiments.
```

## 11. Run a blameless retro after an incident
**When to use:** after a production incident, with tension in the team.
```
Help me plan a blameless retro after <incident>. Tensions: <roles and issues, briefly>. Include ground rules, a timeline exercise, how to redirect blame to systems, inclusion of quiet and remote members, and what to take offline.
```

## 12. Summarize retro notes into experiments
**When to use:** after the retro, with a board full of sticky notes.
```
Here are our retro notes: <paste>. Cluster them into themes, flag any note that names an individual so I can rephrase it, and draft up to 3 experiments with owner, measure and review date.
```

## 13. Check the Scrum prerequisites
**When to use:** Scrum isn't working despite good ceremonies.
```
Assess our Scrum prerequisites from the book: CI/CD, organizational culture with executive sponsorship, and respect. Here's our situation: <...>. Which is weakest, what's the evidence, and what can I do from my position?
```

## 14. Keep architecture healthy in Scrum
**When to use:** "agile means no architecture" is creeping in.
```
We're starting <product/feature> in Scrum. Using the book's "myth of architecture in Scrum", help me plan: which architectural components to build in the first sprint(s), how to review architecture during sprints, and whether we need an Architectural Review Group.
```
