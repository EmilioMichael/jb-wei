---
title: "Citystory"
description: "A new way to read the city. Discover places through sourced stories, community knowledge, and AI-assisted research."
category: "Product"
tags: ["AI agents", "Maps", "Community"]
published: true
featured: true
featuredOrder: 1
projectOrder: 1
year: "In development"
visual: "city"
cover: "images/projects/citystory/real-place.webp"
gallery: [{"src": "images/projects/citystory/real-place.webp", "alt": "CityWiki place details beside its demonstration map.", "caption": "Jefferson Market Library: place details and highlights. Demo data and preview map."}, {"src": "images/projects/citystory/real-map.webp", "alt": "CityWiki exploration map with place markers and navigation.", "caption": "Explore places through the CityWiki map. Demo data and preview map."}, {"src": "images/projects/citystory/real-story.webp", "alt": "CityWiki story reader displayed alongside the place map.", "caption": "Read a place story alongside its location. Demo data."}]
---

## Background
A map can tell you where a place is, but rarely why it matters. Local history, architectural details, and community stories often live in disconnected sources. Citystory explores a richer way to discover the city: start with a place, then uncover the people, events, and decisions that shaped it.

## Project introduction
The application, branded CityWiki, combines a mobile-first map with sourced place records and community storytelling. AI supports the research process, while review and version history help keep published information accountable. The product is in development.

## Key functionalities
- **Map-based discovery:** search for places and neighborhoods, select locations, and explore their context without leaving the map.
- **Place cards:** bring together an introduction, highlights, timelines, basic facts, and associated stories.
- **Sourced stories:** read narratives with references, contribute a perspective, and suggest corrections.
- **AI-assisted research:** generate a structured research proposal for a place card using web search and source material.
- **Reviewed contributions:** approve changes against a specific record version, preserving history and identifying conflicting edits.
- **Personal exploration:** save places and keep track of visits through check-ins and a footprint view.

## Product approach
The central decision is to treat AI research as a draft that can be inspected. A generated answer becomes a proposal, and published records retain a traceable history. This connects the speed of AI-assisted discovery with the accountability needed for a shared knowledge resource.

## High-level tech stack
**Next.js, React, and TypeScript** power the interface. **Google Maps** provides the map and place integrations. **Supabase/PostgreSQL** stores place records, story versions, and community activity. An **OpenAI Responses API** research workflow uses web search and structured outputs to prepare reviewable updates.
