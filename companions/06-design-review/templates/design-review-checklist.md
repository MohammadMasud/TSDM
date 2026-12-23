# Design Review Checklist

<!-- For reviewers. Chapter 6: reviewers ensure the design meets the requirements and the software quality attributes. Mark each item ✓ (fine), C (condition: fix before or during implementation), B (blocker: revisit before go-ahead), or N/A. Comment on the design, never the designer. -->

Feature: <...>  Reviewer (role): <...>  Date: <...>

## Requirements fit
- [ ] The requirement is clear and has acceptance criteria (GIGO check passed)
- [ ] The design addresses every acceptance criterion
- [ ] Non-functional targets are stated and addressed
- [ ] Assumptions are listed and reasonable

## Alternatives and intent
- [ ] The intent is clear in a few sentences
- [ ] At least one alternative was considered for each key decision
- [ ] The chosen option's rationale is convincing

## Functional design
- [ ] Main process flows and error paths are described
- [ ] External integrations: contracts, failure handling, test environments
- [ ] Data model changes are explicit (tables, columns, views, relationships)
- [ ] Data migration and transformation plan, if needed
- [ ] Public API changes are versioned or backward-compatible

## Quality attributes
- [ ] Security (authentication, authorization, data protection, secrets); security function involved where needed
- [ ] Performance targets and how they'll be measured
- [ ] Scalability for expected growth
- [ ] Availability, resilience, failure modes
- [ ] Testability: unit test approach and coverage goal; integration test approach
- [ ] Maintainability and development efficiency

## Topology and operations
- [ ] Tech stack choices (new libraries or tools justified)
- [ ] Production and disaster recovery topology
- [ ] Monitoring and alerting (automated)
- [ ] Release, rollback and feature-flag approach
- [ ] Production support plan before rollout

## Risk, debt and deviation
- [ ] Risks have owners
- [ ] Technical debt is documented with a repayment plan (and no functional bugs are being "accepted")
- [ ] The deviation rule is agreed: what changes during implementation need to come back to review

## Reviewer's top 3 concerns
1. <...>
2. <...>
3. <...>

Recommendation: <Approve / Approve with conditions / Revisit>
