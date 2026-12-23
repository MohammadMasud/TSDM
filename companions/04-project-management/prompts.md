# Prompts: Chapter 4, Software Project Management

Ready-to-use prompts. Replace the `<...>` parts. They work with the `project-management-companion` subagent in Claude Code or with the [role card](../../role-cards/project-management-companion.md) in any assistant. Use role labels, never real names.

## 1. Charter a project nobody chartered
**When to use:** the project started on a verbal agreement, and you can feel people already drifting on why it exists.
```
Help me write a Project Charter for <project>. What I know: business goal <...>, customer <...>, rough date <...>, budget <known / unknown>, sponsor <role>. Ask me up to 6 questions, record unknowns as open questions, and separate project deliverables from product features. Give me an email version and a template version.
```

## 2. Charter by email
**When to use:** your organization doesn't do formal charters, but you want the agreement on record.
```
Turn this into a short charter email to my director (<role>) that confirms business value, scope of deliverables, target dates with confidence, budget, stakeholders and the top 3 risks, and asks for a reply to confirm: <paste notes>
```

## 3. Map the stakeholders
**When to use:** at initiation, or when a project suddenly meets resistance.
```
For <project>, help me map stakeholders into: who funds it, who uses it, who approves it before go-live, and who might resist it actively or passively. For each, suggest what they care about and how to engage them. Context: <...>
```

## 4. Build the project management plan
**When to use:** after the charter is approved, before the team starts sprinting.
```
Using the project-plan-outline template, help me right-size a plan for <project> (<size, duration, SDLC>). Tell me which sections I can keep to a few bullets and which need real detail, and why.
```

## 5. Find the critical path and single points of failure
**When to use:** you have milestones but aren't sure what really drives the end date.
```
Here are our milestones and dependencies: <paste>. Shared people: <e.g., DevOps at 50%>. Help me identify the critical path and any single points of failure, and suggest a mitigation for each.
```

## 6. Start or review a RAID log
**When to use:** planning time, or when status starts slipping.
```
Help me build a RAID log for <project>. Interview me with questions about what could make us miss the next milestone, what we're assuming, what's already gone wrong, and who we depend on. Score risks (likelihood × impact), give each a response type, owner role and review date.
```

## 7. Draft the weekly status from raw activity
**When to use:** Thursday afternoon, with a tracker export and no time.
```
Draft this week's status for <project> from the following. Mark each statement [from data] or [inferred]. Propose RAG for scope, schedule, budget, quality and team, and ask me to confirm. Make every ask yes/no-able.
Last week's status: <paste>
Tracker / sprint / PR summary: <paste>
My notes: <paste>
```

## 8. Explain a color change
**When to use:** last week was green, this week isn't.
```
My status changed from <color> to <color> because <facts>. Help me write a 4-sentence explanation for my sponsor that is honest, shows what changed, what we're doing about it, and what I need from them.
```

## 9. Handle a scope change request
**When to use:** someone asks for "a small addition, same date".
```
Our PO (role) is asking to add <change> to <project> without moving the date. Help me fill in a change request: impact on scope, schedule, cost, quality, risk and the team, and at least 4 options (swap, extend, defer, reject). Then help me rehearse the conversation.
```

## 10. Write a minimal change management plan
**When to use:** changes keep arriving in hallways and chat messages.
```
Write a one-page change management plan for <project> that says who can request a change, how, who analyzes the impact, who decides at which threshold, and how decisions are communicated. Keep it "sweet and simple".
```

## 11. Write a communication plan
**When to use:** stakeholders say they "never know what's going on".
```
Create a communication plan for <project> covering: status artifact and frequency, how risks are communicated, channels, and the escalation path with contacts (roles). Audiences: <sponsor, customer, team, other teams>.
```

## 12. Weather-forecast the project
**When to use:** monthly, or before a planning or budget cycle.
```
Help me "weather forecast" <project> for the next 4–8 weeks. Micro factors: <cost, risks, scope, changes, stakeholders>. Macro factors: <company priorities, competing projects, budget climate>. What could change our status, and what early signals should I watch?
```

## 13. Close the project properly
**When to use:** the project ends, is cancelled, or moves to operations.
```
Help me close <project> (<completed / cancelled / handed over>). Walk me through the due-diligence checklist, compare planned vs actual against this charter: <paste>, check every team role has a next assignment, and plan a 60-minute blameless lessons learned.
```

## 14. Turn lessons learned into real change
**When to use:** after a retrospective that produced a long list nobody will read.
```
Here are our lessons learned: <paste>. Group them, pick the 3–5 with most leverage, and give each an action, an owner role and a destination (team practice, template change, org process, next project's charter).
```
