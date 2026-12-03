---
name: repository-readme
description: Apply the repository README convention when writing or reviewing a root README, or moving setup instructions and examples into task guides.
---

# Repository README

Owns the root `README.md` and what moves out of it into task guides.

- Write it for a first-time visitor, a person or an AI. Open with the title and one sentence on what the project does.
- Directly under them, before any other section, draw the project as a [diagram](../diagram/SKILL.md): its boundary as a named `subgraph`, the parts that run inside it, and the people, services and stores it talks to outside, each edge labelled with what moves and pointing from the side that starts the exchange. Name each box by the word the prose and the code use. Update the diagram in the change that moves the boundary or adds or removes a part or an outside dependency.
- After the diagram, give the shortest useful way to start, such as a command and what the visitor should see, then link the guides they likely need next, with link text that names the task.
- Put installation variants, configuration, worked examples, reference and troubleshooting in the relevant `docs/<topic>/README.md`, by the [topic page convention](../topic-page/SKILL.md). A moved how-to keeps the prerequisites, commands and examples a reader needs to finish the task; link its new home from the overview and update every link the move affects.
- Use relative links within the repository, and check their targets, including heading anchors, mechanically.

## Check

Cover all but the diagram and check that it alone shows the boundary, what runs inside and what is outside; then check that a visitor can take the first step and find the next guide, and that each moved procedure still works from the root link to its last step.
