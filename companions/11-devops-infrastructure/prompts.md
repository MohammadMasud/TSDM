# Chapter 11 prompts: DevOps and infrastructure

Fill in the `<…>` parts. Never paste secrets, credentials or internal hostnames. Works with the `devops-maturity-advisor` subagent or its role card.

### 1. Walk the release
**When to use:** you want to understand how code reaches production.
```
Help me run a 45-minute walk-through of our last release with <roles>. Give me the questions to trace a change from commit to production, marking each step manual or automated, its duration, who can do it, and what went wrong last time.
```

### 2. Quick maturity check
**When to use:** you've inherited a team or a pipeline.
```
Here's how we build and deploy today: <description>. Score us 1–4 on source control, build management, CI, deployment, environments and cloud, monitoring, and people and knowledge. Give evidence for each score and the riskiest constraint.
```

### 3. Remove a single point of failure
**When to use:** one person holds critical deployment knowledge.
```
Only <role> can <critical step>. They're <shared/overloaded/etc.>. Build a 6-week plan to raise the bus factor to at least 2: pairing, runbook, shadowed deploys, then a reverse-shadowed deploy. Frame it so the person feels valued, not blamed.
```

### 4. Explain CI to a stakeholder
**When to use:** a product owner or director asks why CI matters.
```
Explain continuous integration, and why our build reports should be visible to management too (Chapter 11), to <audience> in under 150 words, tied to <our recent problem>.
```

### 5. Cloud type and topology
**When to use:** the organization debates private, public or hybrid cloud, or SaaS/PaaS/IaaS.
```
We're considering <options> for <workload>. Constraints: <security, data residency, budget, skills>. Using Chapter 11's framing (types, topology, cooking vs eating out, lease vs buy), lay out the trade-offs and the questions finance and security should answer. Don't invent prices.
```

### 6. Cloud cost sanity check
**When to use:** someone claims the cloud will be cheaper (or more expensive).
```
<Claim about cloud cost>. Help me test it with the Chapter 11 cost-model lens: long-term demand, switching costs, operations and depreciation on-prem vs pay-as-you-use. What data do I need from the team and finance?
```

### 7. Baseline DORA metrics
**When to use:** you want a team-level picture of delivery performance. (🆕 beyond the book)
```
Help me estimate deployment frequency, lead time for changes, change failure rate and time to restore for my team from this information: <deploy history, incidents>. Label what's estimated and suggest how to measure each properly. Team level only.
```

### 8. Make the case for investment
**When to use:** you need time or money for pipeline work.
```
Draft a one-page case to <director> for <improvement>. Current pain: <…>. Expected outcomes: <…>. What I need: <time / share of a shared engineer / training>. Use business terms: incidents, recovery time, hours lost to manual work, key-person risk.
```

### 9. Negotiate a shared engineer's time
**When to use:** your DevOps person is split with another team.
```
<Role> is shared 50% with another team. I need <x> hours over <period> for <work>. Help me prepare a conversation with the other manager that's collaborative and offers something in return.
```

### 10. Monitoring that helps
**When to use:** alerts are noisy, or incidents are found by customers first.
```
Our monitoring today: <…>. Recent incidents were detected by <…>. Suggest what application and infrastructure signals to watch (Chapter 11), who should get which alerts, and how to cut noise.
```
