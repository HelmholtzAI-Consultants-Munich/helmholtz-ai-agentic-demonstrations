---
title: Automated Scoring of Memory Impairment
name: Automated Scoring of Memory Impairment
short: Memory Impairment Scoring
summary: "An agent that scores memory impairment tests automatically."
cluster: workflows
order: 5
teams: [health]
images:
  - src: ./image38.png
    alt: "Free-recall scoring pipeline: transcripts and a rubric go to a language model, each model is run the same way, and its scores are compared with human raters"
    crop: [0, 0.1011, 0, 0.0669]
  - src: ./image26.png
    alt: "Transcription interface with an audio waveform and a German recall transcript"
  - src: ./image23.png
    alt: "Results table comparing each model's scores with those of human raters"
    crop: [0, 0, 0.2877, 0]
card:
  image: ./image26.png
  crop: [0.12, 0.05, 0.12, 0.38]
---

Voice transcripts are automatically transferred to the agent for scoring. The consultants maintain both the scoring interface and the agent loop.
