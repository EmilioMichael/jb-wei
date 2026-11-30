---
title: "SmartCourt"
description: "Computer vision for basketball performance data, player tracking, and automatic highlights."
category: "Product"
tags: ["Data-driven", "Physical+Digital Hybrid", "UI&UX", "Machine learning", "Computer vision", "Sport tech"]
published: true
featured: false
featuredOrder: 99
projectOrder: 15
year: "2020–2021"
visual: "research"
cover: "images/projects/smartcourt/01.webp"
gallery: [{"src": "images/projects/smartcourt/01.webp", "alt": "SmartCourt basketball analysis example with player overlays and an application interface.", "caption": "SmartCourt basketball analysis example with player overlays and an application interface."}, {"src": "images/projects/smartcourt/02.webp", "alt": "Early user-needs and product-journey exploration for amateur basketball.", "caption": "Early user-needs and product-journey exploration for amateur basketball."}]
wordpressId: 673
---

## Background
Amateur basketball players often lack the performance records and shareable highlights available in professional sport. Capturing that information manually is time-consuming, and wearable devices alone do not describe the full game. SmartCourt explored whether a camera and computer vision could provide an accessible alternative.

## Project introduction
SmartCourt began as a basketball data-collection prototype that I developed with Dr. Yuanda Hu in December 2020. I later joined ZHESHI in a product director role focused primarily on product management, helping build products for the Shanghai Basketball Association.

## Key functionalities
- **Player identification:** distinguish and track players through re-identification techniques.
- **Ball detection:** locate the basketball in video frames as an input to activity analysis.
- **Motion analysis:** use pose information to support classification of basketball movements.
- **Performance capture:** connect video analysis with the goal of automatically collecting basketball data and highlights.
- **Product delivery:** extend the prototype into basketball application and league-service work with the ZHESHI team.

## Product approach
The aim was to make basketball recording useful at the amateur-court level: information players could learn from and video they could share. The work moved from a technical prototype toward questions of court infrastructure, user experience, and delivery for organized games. App launch and data/AR livestreaming work are milestones from the 2020–2021 project period.

## High-level tech stack
A **camera-based video pipeline** combines **ReID** for player identification, **YOLOv5** for ball detection, and **OpenPose-based motion analysis**. These computer-vision components underpin the prototype’s basketball tracking workflow.

## Demonstrations
[My prototype demonstration](https://youtu.be/QGj_kN1sRYY) · [ZHESHI team demonstration](https://youtu.be/TUiRO8SHVj8).
