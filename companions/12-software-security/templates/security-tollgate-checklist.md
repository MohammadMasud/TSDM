# Security tollgate checklist

<!-- Chapter 12: define a "Tollgate" at every SDLC stage with pass-through criteria. The book's examples are included; adjust thresholds with your security function. -->

**Product / release:**
**Date:**

## Requirements tollgate
- [ ] Authentication and authorization requirements written
- [ ] Abuse cases written, informed by the threat model
- [ ] Security requirements signed off by: <!-- book's example: the Information Security Officer -->
- **Pass?** yes / no **Signed off by (role), date:**

## Design tollgate
- [ ] Security designed alongside functionality (not added later)
- [ ] Encryption in transit; second layer for highly confidential assets where needed
- [ ] Data masking on a need-to-know basis
- [ ] Frameworks that prevent known attack classes (e.g., an ORM against SQL injection)
- [ ] Every access and access attempt logged
- [ ] Confidential data movement traced
- **Pass?** **Signed off by, date:**

## Development tollgate
- [ ] Static security analysis run in developer workflow and CI
- [ ] Critical vulnerabilities resolved: ____% <!-- book's example: 100% critical, 80% moderate -->
- [ ] Moderate vulnerabilities resolved: ____%
- [ ] Dependencies reviewed; AI-suggested packages verified (🆕 beyond the book)
- **Pass?** **Signed off by, date:**

## Testing tollgate
- [ ] Security test cases executed: ____% <!-- book's example: 100%, with provable evidence -->
- [ ] Evidence attached
- **Pass?** **Signed off by, date:**

## Deployment tollgate
- [ ] Operating system hardening confirmed
- [ ] Platform security (application, database, web servers) confirmed
- [ ] Network security confirmed
- [ ] Physical security of servers confirmed (or provider attestation)
- [ ] Monitoring and alerting live before go-live
- **Pass?** **Signed off by, date:**

## Exceptions
<!-- Any gate passed with an exception: what, why, who accepted the risk, and the date it will be fixed. -->
| Gate | Exception | Risk accepted by (role) | Fix by |
|---|---|---|---|
| | | | |
