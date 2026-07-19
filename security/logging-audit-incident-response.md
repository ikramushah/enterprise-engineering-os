# Security Logging, Audit, and Incident Response

## Security logging

Record relevant events such as:

- Authentication success and failure
- Authorization denial
- Privileged action
- Administrative configuration change
- Credential rotation
- Sensitive-data export
- Security policy change
- Webhook verification failure
- Rate-limit or abuse trigger
- Suspicious input
- Security-control failure

Do not log secrets or excessive sensitive data.

Security logs should include:

- Timestamp
- Actor or workload identity
- Action
- Resource
- Result
- Correlation or trace identifier
- Source context where safe
- Stable event type

## Audit

Audit records should be:

- Append-oriented
- Protected from ordinary modification
- Time synchronized
- Retained appropriately
- Queryable
- Access controlled

## Incident response

Every production project should define:

1. Detection
2. Triage
3. Containment
4. Eradication
5. Recovery
6. Communication
7. Evidence preservation
8. Post-incident review
9. Control improvement

Maintain:

- Incident contacts
- Severity definitions
- Escalation path
- Credential rotation procedures
- Data breach assessment procedure
- Customer or regulator notification criteria
- Forensic preservation guidance
