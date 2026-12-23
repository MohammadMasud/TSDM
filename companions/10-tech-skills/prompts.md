# Chapter 10 prompts: tech skills of a manager

Fill in the `<…>` parts. Works with the `tech-advisor-for-managers` subagent or its role card.

### 1. Explain a concept at my level
**When to use:** a term keeps coming up and you're nodding along.
```
Explain <concept: e.g., eventual consistency / Liskov Substitution / API gateway> for a manager who used to code but is rusty. Give a plain-language explanation, one analogy, why it matters for decisions I make, and two questions I could ask my team about it.
```

### 2. Prepare for an architecture proposal
**When to use:** an engineer is proposing a new architecture.
```
<Role> is proposing <architecture change> for <system> because <reason>. Give me 6–8 questions covering the problem, operations, ownership (Conway's Law), cost of ownership and the smallest proof of concept. I'm the <decider/approver/sponsor>.
```

### 3. Compare architecture options
**When to use:** the team is torn between styles.
```
Compare <option A> and <option B> for <system/goal> in a table: what each enables, costs now, costs over time, risks, and what team structure it assumes. Our constraints: <team size, DevOps capacity, deadline>.
```

### 4. Sanity-check a scalability plan
**When to use:** someone says "we need to scale".
```
Our team says <system> needs to scale because <evidence>. Help me ask whether the bottleneck is processing or data, and whether load balancing, caching or async processing would do before sharding or a re-architecture. What data should we bring?
```

### 5. Write a trade-off brief for my director
**When to use:** you need a decision or budget from someone non-technical.
```
Write a one-page trade-off brief for <audience> on <decision>. Options: <A>, <B>. Team recommendation: <…>. Dissent: <…>. Include costs now and over time, what would change the answer, reversibility and the ask.
```

### 6. Make technical debt visible
**When to use:** debt is slowing the team but no one funds it.
```
Help me write a "Technical Debt to Pay" note (Chapter 10) for <system/release>. Known shortcuts: <list>. For each, estimate the cost per release of leaving it, the trigger to pay it down, and a suggested owner role.
```

### 7. Decide between refactor and rewrite
**When to use:** the team wants to "rewrite it from scratch".
```
The team wants to rewrite <component>. Symptoms: <…>. Test coverage: <…>. Expected remaining life: <…>. Using Chapter 10's refactoring guidance (tests first, bad smells, architectural refactoring), help me ask the right questions and lay out refactor vs rewrite vs leave alone.
```

### 8. Agree clean code standards
**When to use:** reviews are inconsistent or heated.
```
Draft a one-page set of clean code working agreements for my team, based on Chapter 10 (DRY, naming, small classes and methods, comments, error handling, unit tests), plus a rule for AI-generated code. Keep it short enough that people will actually use it.
```

### 9. Spot Conway's Law at work
**When to use:** the architecture seems to mirror team politics.
```
Here's our team structure: <…>. Here's our system's structure: <…>. Where might Conway's Law be shaping the design, and what organizational change (not technical change) could help?
```

### 10. Read a design doc before the meeting
**When to use:** you've received a design doc and have 20 minutes.
```
Here's a summary of a design doc: <paste>. List the unstated assumptions, single points of failure, scalability limits and operational questions, phrased as questions for the author. Don't rewrite the design.
```

### 11. Explain SOLID or a pattern to a non-engineer
**When to use:** a stakeholder asks why "doing it properly" takes longer.
```
Explain why <principle/pattern> matters, in business terms, to <audience>, in under 120 words. Use one analogy and connect it to cost of change.
```

### 12. Build my technical learning plan
**When to use:** you want to stay credible without coding daily.
```
I'm a new manager with <background>. Using the Chapter 10 skills list (OOP and SOLID, patterns, architecture styles, data modeling, NoSQL, system design, scalability, clean code, refactoring), build a 12-week, 2-hours-a-week learning plan with one practical activity per topic that I can do with my team.
```
