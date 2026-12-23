# Chapter 13 prompts: the art of software development

Fill in the `<…>` parts. Use role labels; keep customer personal data out. Works with the `delivery-lifecycle-advisor` subagent or its role card.

### 1. Kick off a project
**When to use:** a new project or major feature is starting.
```
Help me plan a 60-minute kickoff for <project>. Goals: share the vision, put the architecture picture in front of everyone (Chapter 13), surface gaps in understanding, and agree how we'll communicate. Team: <roles>.
```

### 2. Build vs reuse an enterprise platform
**When to use:** someone pushes to reuse a "general purpose" internal system.
```
We're considering reusing <enterprise system> for <need>. Using Chapter 13's advice (early working software vs future limits; design for decoupling; change requests vs a small parallel build), lay out the options and the questions to ask its owners.
```

### 3. Fix "everything is priority 1"
**When to use:** the product owner ranks every requirement as top priority.
```
Our product owner has ranked <n> requirements all as priority 1. Using Chapter 13 (numeric ranking from 1, deal with the emotional situation first), help me plan a conversation and a ranking exercise that gets a real order without damaging the relationship.
```

### 4. Peel a camouflaged solution
**When to use:** a user asks for a specific solution, not a problem.
```
A user asked for <requested solution>. Give me design-thinking style questions to uncover the problem statement, and suggest how to involve them in shaping the solution so they share ownership.
```

### 5. Get off the whiteboard
**When to use:** design has run for weeks without code.
```
We've been designing <feature> for <weeks> without code. Help me propose a time-boxed proof in code that tests our riskiest assumption, and how to frame it to the team without dismissing the design work.
```

### 6. Protect SQA time
**When to use:** development slipped and QA time is about to be squeezed.
```
Development is <n> days late on <release>, and the go-live date is fixed. Help me prepare options (scope, date, conscious partial testing with sign-off) so QA time isn't silently squeezed, and a message to <stakeholders>.
```

### 7. Release readiness review
**When to use:** a few days before a release.
```
Run a release readiness review for <release> shipping <date>. Here's what I know: scope <…>, test status <…>, deployment method <…>, rollback <…>, monitoring <…>, support readiness <…>. Mark each area ready / at risk / not ready, list the risks, and recommend go / go with conditions / no-go.
```

### 8. Plan operational readiness
**When to use:** early in a project, or when launch is approaching.
```
Draft an operational readiness plan for <feature/product>: end-user training, support process, runbooks, on-call, monitoring, and a support simulation before launch. Note what usually gets dropped in crunch time and how to protect it.
```

### 9. Design a support simulation
**When to use:** you want to test the support process before launch.
```
Design a 60-minute support simulation for <feature>: three realistic customer issues (one "how do I", one bug, one outage), who plays what, what we measure, and how we capture improvements.
```

### 10. Blameless incident review
**When to use:** after a customer-impacting incident.
```
Help me facilitate a blameless review of <incident summary>. Draft the agenda, ground rules, timeline questions, the lifecycle areas to examine for contributing causes, and phrases to keep it blameless.
```

### 11. Spot patterns across incidents
**When to use:** incidents keep happening.
```
Here are summaries of our last <n> incidents (no personal data): <…>. Group the contributing causes by lifecycle area (requirements, testing, SQA, build and deploy, release, operations, conditions) and suggest the two systemic changes with the biggest payoff.
```

### 12. Coach debugging without taking over
**When to use:** the team is stuck on a production bug.
```
The team is stuck on <symptoms>. Using the Chapter 13 debugging arts (what changed, don't discount anything, deductive reasoning, first-hand data, intuition), give me questions to ask that help them without grabbing the keyboard.
```
