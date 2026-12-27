# Security

## Reporting a vulnerability

If you find something that could be used to attack roadmapper, or the GitLab or Notion account it runs with, please do not post it in a public issue. Use the private report instead: open the [Security tab](https://github.com/muellerei/roadmapper/security) of the repository and choose "Report a vulnerability". Say what you found, which version or commit you used, and how to reproduce it. A half-written report is welcome too, and so is a "this looks odd, am I wrong?".

Please leave out tokens, real project paths and ticket titles. A shape like `acme/product&7` says as much.

I read every report. I cannot promise a time for the answer.

## What roadmapper can reach

- **GitLab, read-only.** It sends GraphQL queries to the `[gitlab].host` you configured. There is no mutation in the code, and the token needs only the scope `read_api`.
- **Notion, what you shared with the integration.** It writes rows to the database you configured and replaces the content of their pages on every run. `roadmapper init` creates missing columns there. A row is never deleted.
- **Your disk, one file.** `roadmapper init` copies the example configuration to `roadmapper.toml` if there is none. A run writes nothing.
- **Tokens, from the environment.** `GITLAB_TOKEN` and `NOTION_TOKEN` are never written to a file.

Issue titles and descriptions do travel to Notion. [Data protection, and how to check it](README.md#data-protection-and-how-to-check-it) has the details and says how to verify them in the source.

## What counts

These are worth a report:

- a token ends up in a file, in the output or at a host other than the one it belongs to
- roadmapper contacts anything besides your GitLab host and the Notion API
- text in an issue, a label or a milestone makes it write outside the configured database, or do more than fill the row and page it belongs to
- something in GitLab is changed

A wrong value on the board is a bug, and a normal issue is the right place for it.

## Supported versions

Fixes go to `main` and into the next release. Older releases are not patched.
