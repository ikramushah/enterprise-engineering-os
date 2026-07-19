# Enterprise Security Canon

Security is a design property, not a final review phase.

Apply security throughout:

```text
Business requirement
    ↓
Threat model
    ↓
Trust boundaries
    ↓
Secure design
    ↓
Secure implementation
    ↓
Automated verification
    ↓
Operational monitoring
    ↓
Incident response
```

## Core principles

1. Use least privilege.
2. Deny by default.
3. Authenticate every trusted identity.
4. Authorize every protected action and resource.
5. Validate everything crossing a trust boundary.
6. Minimize sensitive data.
7. Encrypt data appropriately in transit and at rest.
8. Isolate tenants and security domains.
9. Keep secrets outside source code.
10. Assume credentials, dependencies, networks, and users may be compromised.
11. Prefer short-lived credentials.
12. Make security-relevant actions auditable.
13. Fail securely.
14. Avoid revealing sensitive internal details in errors.
15. Patch and rotate continuously.
16. Treat build systems and dependencies as production attack surfaces.
17. Design for detection, containment, recovery, and evidence preservation.
18. Document accepted security risks.

## Trust boundaries

For every significant feature, identify:

- External users
- Internal users
- Services
- Administrative interfaces
- Databases
- Message brokers
- Object storage
- Third-party systems
- Cloud control planes
- CI/CD systems
- Model or AI providers
- Browser and mobile clients
- Tenant boundaries

Every boundary crossing requires explicit validation, authentication, authorization, and safe serialization.

## Security ownership

Every production system must define:

- System owner
- Data owner
- Security owner
- Incident escalation path
- Vulnerability triage owner
- Credential rotation owner
- Patch and upgrade owner
