---
title: RNA-Seq analysis Pipeline
name: RNA-Seq Analysis Pipeline
short: RNA-Seq Pipeline
summary: "An agent in RStudio that runs the core facility's RNA sequencing (RNA-Seq) analysis end to end, from quality report to gene expression matrix."
cluster: workflows
order: 3
teams: [health]
collaborators: [cf-bios-hmgu]
consultants: [karol-szustakowski]
images:
  - src: ./image28.png
    alt: "Layers of the pipeline: Posit Agent with Blablador or Azure, RStudio, a Nextflow runner and nf-core/rnaseq, which produces the QC report and gene expression matrix"
  - src: ./image29.png
    alt: "RStudio with the Posit Assistant editing the analysis scripts"
card:
  image: ./image29.png
  crop: [0, 0, 0, 0.38]
---

An RStudio native pipeline for RNA-Seq analysis based on the pipeline provided by the core facility. It carries out the entire RNA-Seq analysis end-to-end, with the optional preprocessing steps. The pipeline has been thoroughly evaluated on several hundred former publications for proper finding retrieval and scientific question answering.
