---
name: adventofcode-daily-reflection
description: Help the user reflect on an Advent of Code day's completed puzzle and fill in its daily notes using their answers, the solution, and the conversation. Use when a day's puzzle is completed or the user asks to capture or update daily learning notes.
---

# Advent of Code daily reflection

When a day's puzzle is complete, offer a brief reflection by asking focused questions that help the user fill in that day's notes. Do not interrupt an unfinished puzzle. If the user asks to reflect on an earlier day, start with that day instead.

1. Read `<day>/NOTES.md`, the day's solution, and the relevant conversation. If the notes file is missing, use `templates/NOTES_TEMPLATE.md` as the starting structure. Identify what is already known and what needs the user's personal perspective.
2. Ask a small, manageable set of specific questions grounded in the actual work, prioritizing bugs and mental friction, refactoring ideas, and topics the user wants to explore. Do not ask for details already provided in the conversation. Use follow-up questions only when useful; accept short answers or a wish to skip.
3. Wait for the user's answers before recording their personal reflections. Then fill the appropriate template sections using their answers, the conversation, and the code. Analyze the pattern, engineering applications, complexity, and Python idioms where evidence supports them. Distinguish the user's experiences from inferred technical observations, and never invent struggles, intentions, or lessons. Note uncertainty and retain TODOs for unanswered items.
4. Preserve the seven template headings, existing useful notes, links, and unrelated work. Update only the relevant day's notes unless the user asks for other changes. Summarize the updates and any remaining TODOs.

If the user postpones or declines reflection, respect that choice and continue with the requested work. Do not research or save reading links just because a topic is listed; use the learning-sources workflow when the user requests it.
