# Existing Project Realignment Playbook

Do not begin with a rewrite.

Review in this order:

1. Business correctness
2. Security and privacy
3. Data integrity
4. Transaction and concurrency behavior
5. Reliability and failure handling
6. Contract compatibility
7. Module boundaries
8. Test confidence
9. Observability
10. Maintainability
11. Performance
12. Style

Then:

1. Add characterization tests.
2. Capture contracts.
3. Fix critical security and integrity risks.
4. Clarify ownership and boundaries.
5. Extract domain behavior.
6. Introduce ports only at meaningful boundaries.
7. Isolate persistence models.
8. Add fitness checks.
9. Refactor incrementally.
10. Document justified exceptions.
