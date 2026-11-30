---
title: "Negoia"
description: "An LLM-aided negotiation practice partner, exploring simulated conversations and informed feedback."
category: "Product"
tags: ["Machine learning", "Generative AI", "Negotiation"]
published: true
featured: false
featuredOrder: 99
projectOrder: 7
year: "2024"
visual: "research"
cover: "images/projects/negoia/01.webp"
gallery: [{"src": "images/projects/negoia/01.webp", "alt": "Negotiation Practice AI Partner interface from the original project.", "caption": "Negoia negotiation practice interface."}]
wordpressId: 1882
---

## Background
Negotiation improves with practice, but a suitable partner is not always available. Rehearsing a difficult conversation also benefits from feedback tied to the skills someone wants to develop. Negoia grew out of Harvard’s January 2024 Negotiation Workshop, with guidance from Professor Alain Verbeke.

## Project introduction
Negoia is an LLM-aided negotiation practice prototype for everyday, non-legal scenarios. Users describe their case and learning goals, then practice with an AI counterpart. The experience combines role-play with on-demand coaching so a learner can pause, reflect, and try another response.

## Key functionalities
- **Scenario preparation:** collect the negotiation context, counterpart role, skills to practice, and difficult tactics to rehearse.
- **Contextual role-play:** generate a counterpart’s goals and alternatives, then maintain the simulated conversation.
- **Targeted suggestions:** request a revised response and an explanation of how it uses the selected negotiation skills.
- **Scenario reset:** start a new exercise without rebuilding the application session.
- **Conversation history:** retain the exchange within the session to support context-aware responses.

## Product approach
Practice is organized around a learner’s specific situation rather than a generic conversation. The counterpart and coaching modes serve different purposes: one creates a challenge, while the other helps the learner reflect. The prototype explores this interaction; improvements in real-world negotiation outcomes have not been measured.

## High-level tech stack
**Python and Streamlit** provide the interactive chat interface and session state. The **OpenAI API** generates role-play and coaching responses. Prompt templates translate scenario details and selected skills into instructions for the model.
