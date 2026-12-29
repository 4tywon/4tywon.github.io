# The Brooklyn Distance (Jekyll blog, GitHub Pages)

## Post text is written by the author, never by AI (non-negotiable)

- Read anything in `_posts/`, `_drafts/` and `pages/` freely for context.
- Never create, edit, move or delete files there by any means, including
  shell commands, scripts and subagents.
- Never write or rewrite text for publication in the author's voice, in files or in
  chat: post bodies, titles, descriptions, captions, alt text, the site tagline,
  or posts for Reddit, Hacker News, social media or email.
- Feedback is fine: point out typos, bugs, math errors, unclear passages or
  missing context. Describe the problem; do not supply replacement prose.
- If a mechanical change to a post is needed (e.g. extracting embedded images),
  write a script outside those folders for the author to run. It must verify that
  nothing but the intended markup changed.
- Templates, styles, config and tooling are fine to edit.
- If the deny rules or the pre-commit hook block something, stop and say so.
  Never work around them or use `--no-verify`.

## Setup on a fresh clone

Enable the pre-commit hook with `git config core.hooksPath .githooks`.
