---
title: "Novus"
description: "An interest-led discovery feed for timely news, events, releases, and opportunities."
category: "Product"
tags: ["Personalization", "AI discovery", "Mobile"]
published: true
featured: true
featuredOrder: 2
projectOrder: 2
year: "In development"
visual: "novus"
cover: "images/projects/novus/real-board.webp"
gallery: [{"src": "images/projects/novus/real-board.webp", "alt": "Novus All Posts board with discovery cards, search, and filters.", "caption": "Browse saved discoveries with search, filters, and a board view. Demo data."}, {"src": "images/projects/novus/real-detail.webp", "alt": "Novus discovery detail dialog showing interests, source, timing, and actions.", "caption": "Discovery details bring together interests, source, timing, and actions. Demo data."}, {"src": "images/projects/novus/real-landing.webp", "alt": "Novus public landing page introducing personalized discovery.", "caption": "Novus landing page introducing personalized discovery."}]
---

## Background
Useful information does not always arrive through the feeds we already follow. An event, release, or opportunity can be relevant to someone’s interests and still pass unnoticed. Novus explores proactive discovery: giving an AI agent a sense of what matters to a person, then helping them decide what deserves attention.

## Project introduction
Novus is an interest-led discovery product spanning a web application and an iOS app in development. Its Radar workflow connects personal interests with timely discoveries, while a saved collection turns fleeting recommendations into information people can revisit or act on.

## Key functionalities
- **Interest profiles:** define topics, priorities, discovery preferences, and location context.
- **Radar scans:** start an agent-backed search and follow its progress, including resuming an ongoing scan on mobile.
- **Discovery review:** inspect a result’s description, related interests, source, timing, and location before keeping or passing it.
- **Saved-post organization:** search, sort, and filter discoveries; browse a board or calendar and revisit liked items.
- **Planning and sharing:** use reminders, calendar actions, community posts, and comments to turn discovery into activity.
- **Post creation:** add a post manually or provide an event URL for background enrichment.

## Product approach
The experience emphasizes relevance and context over an endless stream. Shared tags connect the interest profile to individual discoveries, and visible sources help people evaluate what the agent found. Web and mobile clients share account permissions and records.

## High-level tech stack
The web app uses **Next.js, React, and TypeScript**. The mobile app uses **React Native and Expo**. **Supabase/PostgreSQL** supports authentication and shared data, while server-side **OpenAI** workflows handle discovery and enrichment. Background jobs, polling, and webhooks support longer-running agent tasks.
