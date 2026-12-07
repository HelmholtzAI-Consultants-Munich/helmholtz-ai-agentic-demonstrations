---
title: DZNE Retrieval System for Neuroscience Research
name: Giovanna – Neuroscience Retrieval
short: Neuroscience retrieval 
summary: "An agentic retrieval system fine-tuned on neuroscience publications from DZNE and UK DRI that finds potential collaborators and tracks topics."
cluster: knowledge
order: 3
teams: [health]
images:
  - src: ./image27.png
    alt: "Architecture: text extraction from institute papers, a fine-tuned embedding model and a retrieval workflow with tools for author search and topic tracking"
  - src: ./image35.png
    alt: "Author similarity heatmaps and an example query listing the most similar papers"
    crop: [0.0178, 0.4708, 0.0022, 0]
  - src: ./image36.png
    alt: "Charts of research topic trends in the institute's publications from 2010 to 2024"
card:
  image: ./image36.png
  crop: [0.03, 0, 0.4, 0.5]
---

An Agentic RAG system fine-tuned on DZNE and UK DRI publications corpus

- The platform design leverages tools to find relevant authors from an institute's publication database for collaboration
- Tracks key research topics across publications and generates visualization of topic trends across the institute
