# Secure Design Guide

## Threat modeling

Perform lightweight threat modeling for:

- New external interfaces
- Authentication changes
- Authorization changes
- Sensitive-data flows
- File upload or processing
- Payment or financial workflows
- Administrative functions
- Multi-tenant features
- Public webhooks
- Messaging consumers
- AI or LLM integrations
- Infrastructure changes
- New third-party integrations

Use STRIDE as a baseline:

| Category | Question |
|---|---|
| Spoofing | Can an attacker pretend to be another user or service? |
| Tampering | Can data or commands be modified without detection? |
| Repudiation | Can a party deny a sensitive action? |
| Information disclosure | Can sensitive information be exposed? |
| Denial of service | Can resources be exhausted or made unavailable? |
| Elevation of privilege | Can a lower-privileged actor gain more access? |

## Security requirements

Define before implementation:

- Authentication method
- Session and token lifecycle
- Authorization model
- Resource ownership
- Tenant isolation
- Data classification
- Retention
- Audit events
- Abuse controls
- Rate limits
- File and payload limits
- Failure behavior
- Incident visibility
- Recovery expectations

## Design reviews

Security review must consider:

- Broken access control
- Insecure direct object reference
- Privilege escalation
- Mass assignment
- Injection
- Cross-site scripting
- Cross-site request forgery
- Server-side request forgery
- Unsafe deserialization
- Path traversal
- File upload abuse
- Credential leakage
- Sensitive-data exposure
- Weak cryptography
- Replay attacks
- Race conditions
- Business-logic abuse
- Denial of service
- Supply-chain compromise
- Misconfiguration
