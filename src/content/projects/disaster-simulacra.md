---
title: "Disaster Simulacra"
description: "Generative AI transforms familiar places into imagined extreme environments to make climate impacts more tangible."
category: "Research"
tags: ["Machine learning", "Climate change", "Generative AI", "Disaster"]
published: true
featured: false
featuredOrder: 99
projectOrder: 13
year: "2024"
visual: "research"
cover: "images/projects/disaster-simulacra/01.webp"
gallery: [{"src": "images/projects/disaster-simulacra/01.webp", "alt": "AI-generated disaster interpretation of Tower Bridge; an illustrative scenario, not a forecast.", "caption": "AI-generated disaster interpretation of Tower Bridge; an illustrative scenario, not a forecast."}, {"src": "images/projects/disaster-simulacra/02.webp", "alt": "Source image of Tower Bridge used in the project comparison.", "caption": "Source image of Tower Bridge used in the project comparison."}, {"src": "images/projects/disaster-simulacra/03.webp", "alt": "Disaster Simulacra image-segmentation and diffusion pipeline.", "caption": "Disaster Simulacra image-segmentation and diffusion pipeline."}, {"src": "images/projects/disaster-simulacra/04.webp", "alt": "Examples of source scenes and generated environmental transformations.", "caption": "Examples of source scenes and generated environmental transformations."}]
wordpressId: 1830
---

## Background
Climate impacts can feel distant when they are encountered only as statistics or images of unfamiliar places. Disaster Simulacra asks whether transforming a recognizable scene can make those possibilities more tangible and encourage people to think about resilience.

## Project introduction
The project uses generative AI to reinterpret photographs as imagined extreme environments. It pairs a source scene with depictions of conditions such as flooding, fire, or drought. I collaborated with Angelina Zhang and was primarily responsible for the technical implementation.

## Key functionalities
- **Source-image input:** begin with a photograph of a familiar building or landscape.
- **Mask-based control:** identify the regions to change while preserving other parts of the scene.
- **Prompt-driven transformation:** describe an environmental condition and generate a corresponding image through diffusion-based inpainting.
- **Scenario exploration:** compare different prompts and resulting transformations of the same surroundings.
- **Before-and-after presentation:** place source and generated images together to support discussion and interpretation.

## Research approach
Recognizable places provide a visual anchor for communicating an abstract subject. Masking gives more control over the transformation than regenerating an entire scene. The outputs are imaginative visualizations, not calibrated forecasts or engineering risk assessments.

## High-level tech stack
The prototype uses **Python, PyTorch, and Hugging Face Diffusers**, including a **Stable Diffusion inpainting pipeline**. **NumPy and Pillow** support image preparation. The experimentation workflow runs in a **Google Colab notebook**, with **Gradio** included for interface experimentation.
