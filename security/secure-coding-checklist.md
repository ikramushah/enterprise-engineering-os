# Secure Coding Checklist

## Input and output

- [ ] Validate all trust-boundary inputs.
- [ ] Enforce type, size, range, format, and allowed-value limits.
- [ ] Reject unexpected fields for sensitive commands.
- [ ] Use parameterized database access.
- [ ] Encode output for its destination context.
- [ ] Avoid dynamic code execution.
- [ ] Avoid unsafe deserialization.
- [ ] Validate filenames, paths, URLs, and redirects.
- [ ] Restrict outbound network destinations where possible.
- [ ] Protect against SSRF for user-influenced URLs.

## Identity and access

- [ ] Authentication is enforced.
- [ ] Authorization is enforced for every protected resource.
- [ ] Tenant ownership is verified server-side.
- [ ] Administrative functions require elevated policy.
- [ ] Tokens validate issuer, audience, signature, expiration, and intended use.
- [ ] Sessions use secure, HTTP-only, same-site cookies where applicable.
- [ ] Logout and revocation behavior is defined.

## Data

- [ ] Sensitive data is classified.
- [ ] Sensitive fields are excluded from logs and telemetry.
- [ ] Encryption requirements are met.
- [ ] Retention and deletion are implemented.
- [ ] Backups receive equivalent protection.
- [ ] Test data does not contain unapproved production data.

## Files

- [ ] File type is verified, not trusted by extension alone.
- [ ] File size is limited.
- [ ] Storage paths are generated safely.
- [ ] Files are scanned where needed.
- [ ] User files are stored outside executable paths.
- [ ] Download authorization is enforced.
- [ ] Metadata is treated as untrusted.

## APIs

- [ ] Rate limits or abuse controls exist where needed.
- [ ] Idempotency exists for sensitive commands.
- [ ] Errors do not expose internal details.
- [ ] Pagination is bounded.
- [ ] Webhooks verify signature, timestamp, replay window, and source.
- [ ] API versions and deprecation are controlled.

## Concurrency and business logic

- [ ] Race conditions are considered.
- [ ] Optimistic or pessimistic concurrency is used where necessary.
- [ ] Financial and inventory operations protect invariants.
- [ ] Duplicate message and request handling is safe.
- [ ] Approval workflows resist bypass.

## Dependencies

- [ ] Dependencies are pinned or locked.
- [ ] Vulnerability scanning is enabled.
- [ ] Licenses are reviewed where required.
- [ ] Unmaintained packages are avoided.
- [ ] Build provenance and artifact integrity are considered.
