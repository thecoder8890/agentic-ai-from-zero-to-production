# Security Policy

## Scope

This policy covers the automation scripts (`scripts/`), runnable examples (`examples/`), CI workflows (`.github/workflows/`), and documentation build configuration in this repository. Vulnerabilities in third-party frameworks, models, or tools listed in the catalog must be reported directly to their respective upstream maintainers.

## Reporting a Vulnerability

- Do **not** open a public GitHub issue for suspected security vulnerabilities, leaked credentials, or unsafe code execution paths.
- Once hosted on GitHub, use GitHub's **Private Vulnerability Reporting** ("Security" tab -> "Report a vulnerability").
- Until a public remote is configured, contact the repository maintainer directly through private channels.

## Security Defaults in This Repository

- Runnable examples never hardcode API keys and default to offline mock adapters.
- Live external model API calls require explicit opt-in flags and environment variables.
- Untrusted code execution and unconstrained shell commands are excluded from default examples.
- CI workflows run with minimal `contents: read` permissions and never execute paid model API calls on pull requests.
