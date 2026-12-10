# Security Policy

## Supported versions

| Version | Supported |
| :--- | :--- |
| 2.x | Yes |
| 1.x | No |

## What to report

This is a text-and-schema skill, not a service, but security issues can still
arise:

- **Prompt injection through chart data.** A malicious MCP server or payload
  embeds instructions in names, notes, nakshatra fields, or JSON strings.
- **Data leakage.** Birth data, coordinates, or readings exposed through logs,
  examples, or test fixtures.
- **Schema abuse.** A payload that causes unsafe parsing, resource exhaustion, or
  silent type coercion.
- **Malicious links or dependencies.** A reference, script, or adapter that
  fetches untrusted content.
- **Harmful output.** A prompt that reliably produces medical, legal, or
  fear-based advice despite the skill's guardrails.

## How to report

Use GitHub's **private vulnerability reporting** for this repository if it is
available. Otherwise, open a minimal issue asking for a private contact channel;
do not include exploit details, personal data, or birth data in the public issue.

Include:

- affected version and file;
- a minimal reproduction, with all personal data removed;
- the expected and actual behaviour;
- any suggested fix.

## Response

Maintainers aim to acknowledge reports within seven days and to publish a fix or
mitigation as soon as practical. Credit is given unless you ask to remain
anonymous.

## Safe harbour

Good-faith security research that respects privacy and does not disrupt the
project is welcome. Do not access, modify, or disclose other people's data.

## Privacy

Birth date, time, and place are personal data. Do not include real birth data in
issues, pull requests, tests, or examples. Use fictional or synthetic charts.

## Not an emergency service

If you are in danger or in a medical or mental-health crisis, contact local
emergency services or a qualified professional. This project cannot provide
emergency help.
