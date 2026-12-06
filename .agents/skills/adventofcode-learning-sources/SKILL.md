---
name: adventofcode-learning-sources
description: Find learning resources for an Advent of Code day's notes or TODOs and save them to GoodLinks. Use when asked to research and save further reading for a day in this repository.
---

# Advent of Code learning sources

1. Read the requested day's `NOTES.md`, especially section 7, and its solution when useful. Focus on the specific concepts the user wants to learn; ignore generic unfilled template prompts. If the day or topic cannot be determined, ask.
2. Search the web for a small, relevant selection. Inspect the sources, favor reliable and accessible explanations or official documentation, and choose complementary material suited to the learning goal. Explain briefly how each resource helps.
3. When the user asks for sources to be saved, add them to GoodLinks with the tag `adventofcode2026` (GoodLinks normalizes tag case). Give each new link a concise summary explaining why to study it and how it relates to the day's TODO. If the user only asks for research, present the sources without saving them.
4. Check for an existing link before saving. For existing entries, add the tag without removing other tags, and preserve existing summaries and read/star status unless the user asks to change them. Avoid duplicates. Report successful saves and any failures; do not claim a save without checking the result.

Prefer available GoodLinks MCP tools. If unavailable, use the official macOS CLI at `/Applications/GoodLinks.app/Contents/MacOS/CLI/goodlinks`; run `link add -h`, `link url -h`, or `link edit -h` for current options. GoodLinks must be running with its API enabled. Do not expose or request API tokens in chat or commit them to the repository. If neither integration works, explain the blocker and provide the researched links.

Only update the day's notes when the user asks for that too. Do not mark learning TODOs complete merely because sources were saved.
