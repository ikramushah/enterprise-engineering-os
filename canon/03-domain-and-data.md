# Domain and Data Canon

Use ubiquitous language.

Model:

- Bounded contexts
- Aggregates
- Entities
- Value objects
- Policies
- Specifications
- Domain services
- Domain events
- Ownership
- Transaction boundaries

Separate:

```text
API DTO
Application DTO
Domain model
ORM model
Database row
Read projection
Event payload
```

Use explicit mappings.

Database constraints reinforce domain integrity but do not replace domain validation.

Default persistence:

- State-based model
- ORM or data mapper in infrastructure
- Repository per aggregate, not per table
- Unit of Work for transaction coordination
- Optimistic concurrency
- Transactional outbox for reliable messaging

Event sourcing requires explicit justification, replay strategy, event versioning, snapshots, privacy handling, and operational ownership.
