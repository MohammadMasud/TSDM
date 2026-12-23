# Prompts: Chapter 14, The Art of Software Development Management

Use with the [metrics-goals-advisor](../../.claude/agents/metrics-goals-advisor.md) subagent or the [role card](../../role-cards/metrics-goals-advisor.md). Use role labels and de-identified numbers (see [PRIVACY-AND-SAFETY.md](../../PRIVACY-AND-SAFETY.md)).

### 1. A starter metrics set
**When to use:** you have no metrics, or too many.
```
My team's goals are <goals>. Our tools: <CI, tracker, incident tool>. Using Chapter 14 "Metrics based management", propose 5–7 outcome metrics (no surveillance), each with a definition, the goal it serves, the expected correlation, the source, how to automate it and the aggregation level.
```

### 2. Read the numbers before the boss does
**When to use:** before a metrics review.
```
Here are our numbers: <data>. Give me a 3-line trend summary, the correlations I should check (what should have moved but didn't?), 3 questions this raises and 1 action. Remind me where the sample is too small to conclude anything.
```

### 3. The missing correlation
**When to use:** a practice improved but outcomes didn't.
```
<Practice metric, e.g. coverage> improved from <x> to <y>, but <outcome metric, e.g. QA bugs> didn't change. Using the Chapter 14 correlation idea, list the likely reasons and how to check each one in a week.
```

### 4. Cascade the goals
**When to use:** quarterly planning or before reviews.
```
Company goal: <...>. Division goal: <...>. Help me draft 2–3 team goals for the team to discuss, make them SMART, attach outcome metrics, and run the golden-rule contradiction check. Also write the prompt I'll give individuals to set their own goals.
```

### 5. Spot goal contradictions
**When to use:** the team is pulled in two directions.
```
These goals are all live: <list across levels>. Which pairs contradict each other or are in tension? For each, suggest a rewrite or a guardrail metric so lower goals never contradict higher ones.
```

### 6. Focus-time audit
**When to use:** developers can't get into flow.
```
Our recurring meetings: <list with days and times>. Time zones: <...>. Count each role's uninterrupted blocks, find the fragmenters, and propose a new week that clusters developer meetings early or late. Add 4 team agreements, including one for me.
```

### 7. Multitasking reality check
**When to use:** people are spread across several projects.
```
<Role label> is working on <N> things: <list>. Using Chapter 14 "Multitasking: myth and truth", help me open a conversation where they choose their own level of multitasking, and suggest a team WIP limit focused on productivity.
```

### 8. Knowledge map and bus factor
**When to use:** one person is the only one who knows a system.
```
Areas: <list>. Team: <role labels>. Help me build a skill matrix (0–3), compute the bus factor per area, and plan how to get every critical area to 2 within a quarter, using pairing, rotation and documentation in the DoD. Also draft how I'll frame it to the expert so it feels like recognition, not replacement.
```

### 9. Should I share this?
**When to use:** you know something sensitive (a reorg, a pivot, budget cuts).
```
I know <describe it without confidential details>. Using Chapter 14 "Sharing information wisely", classify it (strategic, tactical, other), apply need-to-know and equity, and help me decide what to say, to whom and when, without ever misinforming.
```

### 10. Consult without bogging down
**When to use:** a team decision keeps getting reopened.
```
The team keeps debating <decision>. Design a timeboxed consultation meeting where everyone is heard and a decision is made at the end regardless. Include how I announce the decision and what to do if it must change later (re-decide in public).
```

### 11. Monthly habits self-check
**When to use:** the first Friday of each month.
```
Here's my month: <bullets>. Score me against the Chapter 14 rules of thumb (trust, respect, leading by example, consultation, information sharing, technical prowess, communication, relationship, metrics, goals, developer's hours, collective knowledge) and pick one habit to improve next month.
```

### 12. Turn "almost done" into numbers
**When to use:** status reports are vague.
```
My team reports status as "nearly done" or "a couple of hours". Help me introduce numeric completion tracking (percent remaining, or 100%-done stories only) without it feeling like micromanagement, and propose how it shows up in our standup and weekly status.
```
