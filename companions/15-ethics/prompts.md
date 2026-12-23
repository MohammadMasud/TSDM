# Prompts: Chapter 15, Ethical Software Development

Use with the [ethics-sounding-board](../../.claude/agents/ethics-sounding-board.md) subagent or the [role card](../../role-cards/ethics-sounding-board.md). Describe practices and roles, not named people (see [PRIVACY-AND-SAFETY.md](../../PRIVACY-AND-SAFETY.md)).

### 1. Something feels off
**When to use:** you're uneasy but can't name why.
```
Here's the situation: <describe it with role labels>. Using Chapter 15, where does this sit (job security, requirements, architecture, coding, documentation)? Run the four ethical-decision questions and the glass-wall test, and tell me honestly whether this is a gray area, clearly fine, or something for HR, legal or compliance.
```

### 2. The indispensable developer
**When to use:** one person controls a system and resists sharing it.
```
<Role label> is the only one who understands <system> and resists documenting it or pairing on it. Help me approach it without accusing them: possible reasons, how to reframe the "myth of job security" as growth, an individual remedy for them, and a team-wide structural remedy.
```

### 3. A requirement that serves someone, not the organization
**When to use:** a requirement duplicates an existing system, or keeps changing in drips.
```
A <role> is requesting <requirement>. We already have <similar capability>, and the scope keeps arriving piecemeal. Using Chapter 15 "Requirement", give me neutral questions to find the true need (Design Thinking), how to document and timestamp what we know, and how to propose an independent review.
```

### 4. Question the motive behind an architecture
**When to use:** a design includes heavyweight or trendy technology.
```
The proposed design includes <technologies> for a system with <users, data volume, growth, latency needs>. For each component, what requirement would justify it? Draft neutral questions I can ask in the review, and a simpler alternative to compare against.
```

### 5. A vested interest from above
**When to use:** a leader is pushing a vendor or tool without evaluation.
```
Senior leadership wants us to use <tool or vendor> for <purpose>. I'm not sure it's the best fit. Using the Chapter 15 structural remedies, help me propose an organization-level comparison of alternatives with pros and cons, framed around company goals, without seeming to challenge the leader personally.
```

### 6. Conway's Law check
**When to use:** before finalizing a design that spans teams.
```
Our design: <summary>. Teams involved: <teams>. Teams we rarely talk to: <teams>. Run a Conway's Law check: where might the design mirror our comfort zones instead of the right structure? Who should I bring in?
```

### 7. Documentation as part of done
**When to use:** documentation is always "later".
```
Our documentation is <state>. Using the Chapter 15 structural remedy, propose bare-minimum documentation criteria to add to our user-story acceptance criteria and Definition of Done, sized so it doesn't slow the team down.
```

### 8. 🆕 AI-generated code accountability
**When to use:** AI-assisted PRs are causing quality or review friction.
```
Our team uses <AI tools>. Problems we see: <large PRs, missing tests, code nobody can explain>. Draft a team AI-use agreement covering accountability (the merger owns it), explainability, PR size, tests in the DoD, disclosure, scanning and respectful review.
```

### 9. 🆕 AI and performance reviews
**When to use:** someone suggests AI-drafted reviews or ratings.
```
My <manager or peer> suggests using AI to draft performance ratings and reviews from tickets, PR stats and 1:1 notes. Help me explain the risks (bias, privacy, explainability, anchoring, accountability), propose a faster ethical alternative, and draft what I'll say. Include when to involve HR.
```

### 10. 🆕 Is this safe to paste?
**When to use:** before putting work content into any AI tool.
```
I want AI help with <task>. The content includes <describe the data types, not the data>. Using PRIVACY-AND-SAFETY.md and Chapter 15's transparency principle, tell me what to strip or replace with role labels, and whether this needs a company-approved tool.
```

### 11. Build a structural remedy
**When to use:** the same gray area keeps coming back.
```
This keeps happening: <pattern>. Individual conversations haven't fixed it. Propose 2–3 structural remedies (independent review, standards, DoD, transparency by default, Conway's Law checkpoint), with the cost and benefit of each, and how I'd introduce them with the team's input.
```
