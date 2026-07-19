# Authentication and Authorization

## Authentication

Prefer established identity standards and providers.

Use:

- OAuth 2.0 where appropriate
- OpenID Connect for identity
- SAML where enterprise federation requires it
- Mutual TLS for selected service identities
- Workload identity rather than static service credentials
- Multi-factor authentication for privileged users
- Short-lived tokens
- Secure session cookies for browser sessions

Avoid:

- Custom password protocols
- Long-lived bearer tokens
- Credentials embedded in applications
- Shared administrator accounts
- Authentication state inferred from client-controlled fields

## Authorization

Authentication answers who the caller is.

Authorization answers what the caller may do to a specific resource.

Use layered controls:

- Scope
- Role
- Tenant
- Resource ownership
- Business state
- Attribute-based policy
- Segregation of duties
- Administrative approval
- Jurisdiction or region

Do not rely only on UI hiding.

Do not trust resource identifiers without checking ownership.

Enforce authorization server-side at every protected operation.

## Privileged access

Privileged operations require:

- Strong authentication
- Explicit role or policy
- Audit logging
- Just-in-time access where possible
- Short duration
- Approval where appropriate
- Separation from normal user interfaces
- Additional monitoring

## Service-to-service identity

Prefer:

- Managed identities
- Workload identity federation
- Short-lived certificates or tokens
- Audience-restricted tokens
- Per-service identities
- Explicit authorization policies

Avoid shared secrets across multiple services.
