# High-Level Design: <feature / requirement>

<!-- Chapter 6: the goal of the HLD is to convey the "intent" of the solution to the reviewer before implementation. Prefer minimalism: if a sketch or a few sentences conveys the intent, that's enough. Target 1–2 pages. -->

| Field | Value |
|---|---|
| Requirement / story | <ID and title> |
| Designer (role) | <...> |
| Reviewers (roles) | <...> |
| Target sprint | <...> |
| Status | <Draft / In review / Approved / Approved with conditions> |

## 1. Requirement check (GIGO)
<!-- Is the requirement good enough to design from? List gaps as questions for the PO. -->
- User and outcome: <...>
- Acceptance criteria present? <Y/N>
- Non-functional expectations stated? <...>
- Open questions: <...>

## 2. High-level estimate
<!-- T-shirt or Fibonacci, with margin of error. It will narrow after design. -->
<e.g., L (roughly 3–5 sprints for one team), ±50%>

## 3. ASR screen
| Question | Y/N/? | Reason |
|---|---|---|
| Large new functionality? | | |
| Changes existing functionality affecting the architecture? | | |
| Significant design change or new tool/library? | | |
| Non-functional impact (security, performance, availability, testability)? | | |
| Public API change? | | |
| Data model change? | | |
| Change to a heavily depended-on class/module? | | |
| Customer-facing UI/UX change? | | |

**ASR?** <Yes / No>. If no, record the reason and go to development planning.

## 4. Intent
<!-- 3–5 sentences. What are we building, how, and why this way? -->
<...>

## 5. Sketch
<!-- Boxes and arrows: components, external systems, data stores, main flows. A photo of a whiteboard is fine; ASCII works too. -->
```
<User> --> <Component A> --> <External system>
                 |
              <Data store>
```

## 6. Key decisions and alternatives
| Decision | Chosen option | Alternatives considered | Why chosen |
|---|---|---|---|
| <...> | <...> | <...> | <...> |

## 7. Quality attributes affected
<!-- Security, performance, scalability, availability, testability, maintainability, UX. One line each on the expected impact. -->
- <...>

## 8. Risks and open questions
- <...>

## 9. Review plan
- Level: <Async / Meeting / Formal or Architectural Review Group>
- Date (synced with sprint cadence): <...>
- Presenter: <designer role>
