# Chapter 12 prompts: software security governance

Fill in the `<…>` parts. Never paste secrets, keys, live vulnerability details or internal network information. Works with the `security-governance-advisor` subagent or its role card.

### 1. CIA for my product
**When to use:** you're starting a security plan.
```
For <product/feature> that handles <assets> for <users> exposed via <internal/internet/partners>, write one-sentence Confidentiality, Integrity and Availability goals (Chapter 12) and the three biggest risks to each.
```

### 2. SMART security goals
**When to use:** your goals sound like slogans.
```
Turn these into 3–5 SMART security goals for <product>: <current vague goals>. Use Chapter 12's examples as a style guide (zero scanner vulnerabilities, logging, notification time, shutdown capability).
```

### 3. Define tollgates
**When to use:** security checks happen inconsistently.
```
Propose security tollgates for each SDLC stage (requirements, design, development, testing, deployment) for my team, with pass criteria and the sign-off role for each. We use <methodology> and have <a security officer / no dedicated security role>.
```

### 4. Sponsor a threat model
**When to use:** a new feature touches sensitive data or authentication.
```
I want my team to threat-model <feature>. Design a 90-minute session following Chapter 12's steps (identify assets, understand the system, understand threats, categorize, rank), who should attend, what I should ask as the manager, and what the output should look like.
```

### 5. Write down our security assumptions
**When to use:** the product's users or exposure might change.
```
List the security assumptions we're probably making about <product> (users, location, network, integrations, data). For each, what would change if the assumption broke, and what should trigger a re-evaluation?
```

### 6. Draft a Security Response Plan outline
**When to use:** nobody knows who does what if something goes wrong.
```
Draft an outline Security Response Plan for <product>: roles and contacts (as role labels), detection, triage, the decision rights to shut down a function, communication, recovery and the feedback into planning. Note where my organization's security and legal teams must lead.
```

### 7. Set a review cadence
**When to use:** security comes up only after problems.
```
Build a security review cadence for my team that fits our existing meetings (<list meetings>): per sprint, per release, monthly and quarterly, using Chapter 12's monitoring areas. Keep the per-sprint part under 10 minutes.
```

### 8. Quantify our security posture
**When to use:** you need to show progress to leadership.
```
Propose a small visual security scorecard for <product> (Chapter 12 says to quantify and visualize monitoring). Suggest 5–7 measures, how to score each, and how to avoid a false sense of security.
```

### 9. Prepare for a controlling decision
**When to use:** monitoring has flagged something unusual.
```
Monitoring shows <signal>. I'm not the incident lead. Help me prepare: what questions to ask, who to call per our response plan, the trade-offs of temporarily shutting down <function> vs continuing, and what to communicate to whom. Remind me where legal or compliance must be involved.
```

### 10. Govern AI-generated code securely
**When to use:** the team uses AI coding assistants. (🆕 beyond the book)
```
Draft security working agreements for AI-assisted development on my team: static analysis and review of AI-generated code, verifying suggested dependencies, what must never be pasted into AI tools, and threat-modeling any AI features in our product. Keep it short and practical.
```
