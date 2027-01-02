# Kindle delivery boundary and status protocol

## Current automation

The GitHub Actions workflow:
1. validates the Markdown reader batch;
2. builds an EPUB 3 file;
3. validates the generated EPUB structure;
4. uploads the EPUB as a GitHub Actions artifact for 30 days.

This is a **build-and-validate pipeline**, not an email-delivery pipeline. It does not send to a Kindle address and cannot confirm that Amazon accepted, converted, or displayed a document.

## Delivery states

Use these states in future delivery records:

- `not_built` — no EPUB output exists.
- `built` — EPUB generation completed.
- `validated` — structural EPUB validation passed.
- `send_pending` — ready for a separately authorized sending step.
- `send_attempted` — sending was attempted; provider acceptance is not yet confirmed.
- `provider_accepted` — mail provider accepted the message.
- `kindle_received` — recipient device/library receipt was independently confirmed.
- `failed` — a named stage failed; record the stage and error.

Never treat `provider_accepted` as equivalent to `kindle_received`.

## Security and authorization

- Never commit SMTP passwords, app passwords, API tokens, or personal recipient addresses to this public repository.
- Email sending requires a separately configured secret or approved mail connector and explicit authorization for the destination and message.
- Do not add a sender credential or recipient address to workflow files, logs, artifacts, or commit messages.
- Keep the first implementation manual or user-triggered. Do not silently send every future build to an external address.

## Manual download

Open the successful GitHub Actions run, find the artifact named `kindle-graded-reader-ser-0011-0020`, and download it. Then send the EPUB to the user's approved Kindle address using a trusted mail client.
