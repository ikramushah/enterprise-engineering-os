# Data Protection and Privacy

## Data classification

Classify data at minimum as:

- Public
- Internal
- Confidential
- Restricted or regulated

Examples of restricted data may include:

- Authentication secrets
- Financial data
- Health data
- Government identifiers
- Children's data
- Private communications
- Encryption keys
- Security logs containing sensitive context

## Data minimization

Collect only what is needed.

Store only what is needed.

Retain only as long as needed.

Share only with authorized parties.

Avoid placing sensitive data in:

- URLs
- Query strings
- Logs
- Metrics labels
- Event names
- Cache keys
- Exception messages
- Analytics payloads
- Source control
- Test fixtures
- Model prompts

## Encryption

Use approved modern cryptography.

Encrypt data:

- In transit
- At rest where required
- In backups
- In object storage
- In inter-service communication where appropriate

Do not invent encryption algorithms.

Centralize key management.

Rotate keys.

Separate key access from data access when practical.

## Privacy

Document:

- Purpose
- Consent or lawful basis where applicable
- Retention
- Deletion
- Export
- Correction
- Access controls
- Audit
- Third-party processing
- Cross-border transfer
- Data-subject handling

Use anonymization, pseudonymization, or tokenization where appropriate.
