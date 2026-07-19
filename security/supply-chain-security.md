# Software Supply-Chain Security

Protect:

- Source repositories
- Developer identities
- CI/CD credentials
- Dependency sources
- Build runners
- Build artifacts
- Containers
- Deployment manifests
- Package registries
- Release signing keys

## Required practices

- Protect main branches.
- Require reviewed pull requests.
- Require status checks.
- Use multi-factor authentication.
- Use least-privilege CI tokens.
- Pin third-party CI actions by immutable version where practical.
- Lock dependencies.
- Scan dependencies and containers.
- Generate an SBOM for significant releases.
- Sign artifacts where platform support exists.
- Separate build and deployment privileges.
- Restrict production deployment.
- Preserve build provenance.
- Review dependency additions.
- Remove unused dependencies.
- Monitor critical vulnerabilities.
- Patch using a risk-based SLA.

## Dependency evaluation

Before adding a dependency, evaluate:

- Necessity
- Maintenance activity
- Security history
- Transitive dependency count
- License
- Community or vendor support
- Release cadence
- Exit strategy
