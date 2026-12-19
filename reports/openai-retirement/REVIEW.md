# Local diff review — RSS Feed Hub

Reviewed the complete migration diff, new files, repository README, request builders,
provider resolution, prompt formats, probe behavior, call sites and test evidence.
All findings below are fixed locally on `codex/openai-2027-retirement`.

| Finding | Trigger and consequence | Fix and regression evidence |
| --- | --- | --- |
| High: provider/default mismatch | `PIPELINE_LLM_PROVIDER=' OpenAI '` (or a padded alias) resolves an OpenAI client but formerly selected the GitHub default, sending GPT-4.1 mini to the direct API after retirement. | Trim provider input consistently. Three padded aliases now agree with the actual client resolver. The new test failed before this fix. |
| Medium: JSON-mode override invalidated | A custom prompt response format `{ "type": "json_object" }` gained an incompatible `json_schema` property, causing an API error. | Add strict schema settings only for `json_schema` formats. The posted JSON-mode body is asserted unchanged and remains bounded. The new test failed before this fix. |
| Medium: probe discarded partial evidence | If a later model call timed out or failed parsing, the probe raised before emitting the usage and outputs of earlier successes. | Stop at the first failure, preserve prior rows, append an error row, and emit JSON with a nonzero CLI exit status. The new failure test initially raised an unhandled timeout. |
| Medium: missing usage looked free | Missing or null usage was either treated as zero spend or caused an exception. | Emit an unknown (`null`) cost estimate when usage is unavailable, retain successful usage when present, and distinguish failed-attempt elapsed time from successful HTTP time. Cover omitted and null usage in mocks. |

The response parser also rejects a non-object API envelope explicitly instead of raising
an incidental attribute error. There are no changes to production credentials, endpoints,
publication behavior or historical cache data in this review.

Validation: the full RSS suite and the dedicated migration suite pass; current counts and
commands are in [TEST-LOG.md](TEST-LOG.md). The real pipeline entry point remains covered with
one RSS fixture, mocked network and temporary outputs. Probe CLI failures are exercised with
synthetic credentials and intercepted HTTP; no real model call occurred.

Remaining verification is unchanged: real project access, model quality, latency, schema
behavior, token limits and billed cost need the separately approved personal-key smoke test.
This local review does not authorize production execution, pushing, merging or publication.
