# Secrets and Secure Configuration

## Secrets

Secrets include:

- Passwords
- API keys
- Signing keys
- Database credentials
- Certificates
- Private keys
- OAuth client secrets
- Webhook secrets
- Encryption keys
- Cloud credentials

Rules:

- Never commit secrets to source control.
- Use a managed secret store.
- Prefer short-lived credentials.
- Rotate regularly and after suspected exposure.
- Restrict by environment and workload.
- Log secret access where supported.
- Scan repositories and build artifacts for secret leakage.
- Do not copy production secrets into development.
- Do not place secrets in container images.
- Do not expose secrets through environment dumps or error pages.

## Configuration

Secure defaults must be production-safe.

Examples:

- Debug disabled
- Detailed errors disabled
- TLS required
- CORS restricted
- Admin endpoints protected
- Schema auto-sync disabled
- Unsafe deserialization disabled
- Directory listing disabled
- Default credentials prohibited
- Test endpoints removed or protected

Configuration changes should be reviewable and auditable.
