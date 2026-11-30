---
title: "SecurePix"
description: "Exploring generative face replacement to reduce unwanted identity exposure in shared photographs."
category: "Product"
tags: ["Machine learning", "Generative AI", "Data Privacy"]
published: true
featured: false
featuredOrder: 99
projectOrder: 9
year: "2023"
visual: "research"
cover: "images/projects/securepix/01.webp"
gallery: [{"src": "images/projects/securepix/01.webp", "alt": "SecurePix pipeline: face detection, attribute recognition, generated faces, and face swapping.", "caption": "SecurePix pipeline: face detection, attribute recognition, generated faces, and face swapping."}, {"src": "images/projects/securepix/02.webp", "alt": "A set of generated faces from the SecurePix experiment.", "caption": "A set of generated faces from the SecurePix experiment."}]
wordpressId: 1846
---

## Background
A photograph shared online can expose people who never chose to appear in it. Conventional blurring can obscure identity but also disrupt the image. SecurePix explores a different approach: replacing recognizable faces with generated alternatives while retaining the surrounding scene.

## Project introduction
SecurePix is a computer-vision and generative-AI prototype for reducing unwanted identity exposure in shared photographs. It combines face analysis, synthetic face generation, and face swapping into a modular image-processing pipeline.

## Key functionalities
- **Face analysis:** identify faces and estimate attributes such as age range to guide candidate selection.
- **Synthetic face generation:** create alternative faces using a pretrained generative model.
- **Candidate matching:** compare generated faces with text descriptions of the desired attributes and retain higher-scoring candidates.
- **Face replacement:** insert selected alternatives into the source image using a pretrained face-swapping model.
- **Visual comparison:** inspect source and processed examples to assess how the transformation affects the photograph.

## Product approach
The pipeline separates detection, generation, and replacement so each stage can be examined independently. Privacy is the motivation, but replacing a face does not remove every identifying clue in a photograph. The prototype demonstrates an approach to image transformation, not guaranteed anonymity.

## High-level tech stack
The pipeline uses **ArcFace and CNN-based face analysis**, **StyleGAN3** for synthetic face generation, **CLIP** for image–text matching, and a **pretrained face-swapping model** for compositing the selected face into the image.

## Demonstration
[Watch the SecurePix project video](https://youtu.be/Fj8eP2j2o3s).
