# Chapter 8 prompts: requirements and estimation

Fill in the `<…>` parts. Use role labels, not names. Each prompt works with the `requirements-estimation-advisor` subagent or with the role card in any assistant.

### 1. Triangulate a requirement
**When to use:** a requirement feels oversized or disconnected from the goal.
```
Triangulate this requirement using the Chapter 8 method (business objective, MVP, total cost of ownership). Requirement: <as written>. Project objective: <objective>. Who asked: <role>. Help me find the true business need and give me three options and a respectful conversation opener.
```

### 2. Separate the need from the solution
**When to use:** the business has handed you a solution disguised as a requirement.
```
This request reads like a solution: <request>. Give me five questions to uncover the problem statement behind it, and two simpler solutions that might solve the same need.
```

### 3. Total cost of ownership check
**When to use:** someone says a feature is "easy" or "just configuration".
```
List the lifetime costs of <feature> beyond the build: regression testing every release, support, documentation, infrastructure, and lock-in risk. Assume <releases per year> releases a year for <years> years. Present it so a non-technical owner can weigh it.
```

### 4. Where are we in the cone?
**When to use:** before giving any number.
```
We're at <stage: idea / approved scope / detailed stories / mid-build> for <project>. Explain what the cone of uncertainty implies for our accuracy right now, and list the three unknowns that would narrow it most, with how to resolve each.
```

### 5. Choose estimation methods
**When to use:** you need an estimate and don't know which model fits.
```
Help me choose two or three estimation methods from Chapter 8 for <project>. Methodology: <Agile/traditional>. What's written down: <one-liner/stories/use cases>. System type: <business app/integration/embedded>. History on similar work: <yes/no>. Explain why each fits and what would make me distrust it.
```

### 6. Plan a Delphi round
**When to use:** you want the team's independent estimates without anchoring.
```
Design a 90-minute Delphi-style estimation round for <scope> with <roles attending>. Include the briefing, how to collect independent best/worst cases, how to discuss the spread, and how to record assumptions and unknowns.
```

### 7. Read the spread
**When to use:** the team's estimates disagree widely.
```
Our estimates for <item> ranged from <low> to <high>. The low estimator assumed <…>; the high estimator assumed <…>. Help me turn the disagreement into a list of unknowns, and decide whether to present a wide range or resolve something first.
```

### 8. Compare two methods
**When to use:** you ran two methods and the results differ.
```
Method A (<name>) gave <result>; method B (<name>) gave <result>. Using the Chapter 8 rule of thumb (within 10–20% is reassuring), what should I conclude and how should I present it?
```

### 9. Write the one-page estimate brief
**When to use:** you're about to present to a sponsor.
```
Draft a one-page estimate brief for <audience> on <project>. Range: <best>–<worst>. Confidence: <x%> for <date>. Scope options: <A>, <B>. Assumptions: <…>. Risks: <…>. Next point where we'll narrow the range: <date and event>.
```

### 10. Handle "just give me a ballpark"
**When to use:** someone wants a number now.
```
<Role> is asking for a ballpark on <project> by <when>, and we haven't sized it. Give me a two-sentence answer that's honest about the cone, offers what I can give by then, and asks which decision the number feeds.
```

### 11. Respond to "can't you do it faster?"
**When to use:** a stakeholder rejects the range.
```
I presented <range> for <project> and <role> said it's too long. Help me respond with scope options and confidence levels instead of shaving the estimate. Keep it collaborative.
```

### 12. Estimation retrospective
**When to use:** a project or release just finished.
```
We estimated <item> at <range> and it took <actual>. Help me run a short estimation retrospective: which assumptions held, which failed, what to record for next time, and how to start building our own history for estimation by analogy. No individual blame.
```
