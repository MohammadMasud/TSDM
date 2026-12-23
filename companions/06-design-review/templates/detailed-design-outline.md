# Detailed Architecture and Design: <feature>

<!-- Chapter 6, "Detail Architecture & Design": elaborate the HLD only because this is an ASR with potential impact on the overall architecture. Cover the four areas below; mark a subsection "Not relevant" with a reason rather than padding it. -->

Links: HLD <link> · Story/epic <ID> · Decision log entry <ID>

## 1. Summary analysis of requirements
### 1.1 Functional requirements (summary)
<...>
### 1.2 Non-functional requirements (quality attributes)
<!-- Targets where possible: e.g., "p95 login < 2s", "99.9% availability during school hours". -->
<...>
### 1.3 Technical specifications
<...>
### 1.4 Assumptions
<...>
### 1.5 Alternatives analyzed
| Option | Pros | Cons | Verdict |
|---|---|---|---|
| <...> | <...> | <...> | <...> |
### 1.6 Proposed solution and rationale
<...>

## 2. Functional systems design
### 2.1 Process design
<!-- Main flows, sequence of steps, error paths. -->
<...>
### 2.2 External systems integration
<!-- Interfaces, protocols, contracts, failure handling, sandbox/test availability. -->
<...>
### 2.3 Data model design
<!-- New or changed tables, columns, views, relationships. -->
<...>
### 2.4 Data migration and transformation
<...>

## 3. Non-functional systems design
| Attribute | Design approach | How it will be tested |
|---|---|---|
| Security | <...> | <...> |
| Performance | <...> | <...> |
| Scalability | <...> | <...> |
| Testability | <unit test approach; target coverage (book: ~80%)> | <...> |
| Development efficiency | <...> | <...> |
| Availability / resilience | <...> | <...> |

## 4. Development and deployment topology
### 4.1 Development tech stack
<...>
### 4.2 Production topology
<...>
### 4.3 Disaster recovery topology
<...>
### 4.4 Monitoring, rollback and release approach
<...>

## 5. Technical debt proposed
<!-- If deadlines prevent meeting all non-functional attributes, say so here. Never acceptable: shipping known functional bugs. -->
| Debt | Reason | Impact | Repayment plan | Owner |
|---|---|---|---|---|
| <...> | <...> | <...> | <...> | <...> |

## 6. Risks and open questions
<...>
