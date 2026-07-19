# Anti-Patterns

Reject or explicitly justify:

- Business logic in controllers
- SQL or ORM access in delivery handlers
- ORM models exposed publicly
- Repository per table without aggregate reasoning
- Generic service dumping grounds
- Production schema auto-sync
- Floating-point money
- Client-controlled tenant identity
- Silent last-write-wins
- Unbounded reads
- Retrying every failure
- Network calls inside long transactions
- Event publication without reliability
- Event sourcing without replay/versioning
- Sensitive data in telemetry
- Shared mutable global state
- Framework leakage into domain policy
- One model reused everywhere
- Microservices without business justification
- Large rewrites without safety nets
- Tests asserting implementation trivia
- Architecture scores without evidence
