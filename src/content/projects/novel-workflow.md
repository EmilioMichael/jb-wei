---
title: "Novel workflow"
description: "A creative partner with a memory: structured AI workflows for stories, chapters, and revisions."
category: "Product"
tags: ["AI agents", "Creative tools", "MCP"]
published: true
featured: true
featuredOrder: 3
projectOrder: 3
year: "In development"
visual: "novel"
cover: "images/projects/novel-workflow/overview.svg"
gallery: [{"src": "images/projects/novel-workflow/overview.svg", "alt": "Diagram of Develop, Plan, Write, and Review stages, supported by versioned records and author approvals.", "caption": "Story development, planning, writing, and review, supported by approval and version history. Workflow diagram."}]
---

## Background
A novel develops across many decisions: characters, world rules, plot, voice, and revisions. AI can generate prose quickly, but long-form work also needs continuity, author control, and a reliable record of what has been approved. A single chat thread makes that structure difficult to maintain.

## Project introduction
Novel workflow is a local creative-writing plugin that turns story development into a sequence of explicit, revisable stages. Twelve skills guide the creative work, while a separate runtime stores materials and checks workflow transitions. The host AI writes and reasons; the runtime manages the project’s durable state.

## Key functionalities
- **Structured story development:** build a brief, characters, world, style, and curated reference materials.
- **Plot and chapter planning:** establish an approved plot and prepare chapter-specific context before drafting.
- **Writing and review:** generate prose, evaluate it, and record feedback against the relevant material.
- **Author approval:** keep important creative decisions explicit, including changes to shared story canon.
- **Versioned revisions:** create chapter revision branches and preserve earlier versions rather than silently replacing them.
- **Persistent continuity:** retain structured records, chapter files, feedback, and progress between sessions.

## Product approach
The design separates creative freedom from state management. Authors can explore alternatives while approved decisions remain stable. Feedback and revisions become part of the project history, making it easier to understand how a manuscript evolved.

## High-level tech stack
**Python** implements the local controller and workflow checks. **SQLite transactions** protect stored records and history. **JSON** carries structured state, while **Markdown** stores prose and readable materials. A **CLI and MCP tools** connect the runtime to the host AI agent.
