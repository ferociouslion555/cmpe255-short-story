# CMPE 255 Short Story: Generalization of Graph Anomaly Detection

**Student:** Ameya Mathew · **Course:** CMPE 255 Data Mining, San José State University · **Term:** Fall 2026

**Topic:** Graph anomaly detection (GAD), which covers outlier and anomaly mining on graph data, and how GAD models generalize to unseen graphs through transfer learning and foundation models.

## Submission links

| Deliverable | Link |
|---|---|
| Medium article | [One Detector for Every Graph? How Graph Anomaly Detection Is Learning to Generalize](https://medium.com/@ameya.mathew/one-detector-for-every-graph-how-graph-anomaly-detection-is-learning-to-generalize-011df8453ca4) |
| Slides on SlideShare | SlideShare uploads unavailable (Dec 13, 2026); see [slides PDF](slides/GAD_Generalization_Short_Story.pdf) |
| Video (10–15 min) | [YouTube](https://www.youtube.com/watch?v=Szet92wYV-c) |
| Slides (PDF) | [`slides/GAD_Generalization_Short_Story.pdf`](slides/GAD_Generalization_Short_Story.pdf) |
| Slides (PPTX) | [`slides/GAD_Generalization_Short_Story.pptx`](slides/GAD_Generalization_Short_Story.pptx) |
| Article source (Markdown) | [`article/medium_article.md`](article/medium_article.md) |

## Primary paper

J. Pan, Y. Zheng, Y. Tan, and Y. Liu, "A Survey of Generalization of Graph Anomaly Detection: From Transfer Learning to Foundation Models," arXiv:2509.06609, September 2025. [arXiv PDF](https://arxiv.org/pdf/2509.06609)

### Additional papers covered

| Paper | Venue | Role in the story |
|---|---|---|
| ARC: A Generalist Graph Anomaly Detector with In-Context Learning | NeurIPS 2024 | Architecture and ablation deep dive |
| Zero-shot Generalist GAD with Unified Neighborhood Prompts (UNPrompt) | IJCAI 2025 | Zero-shot baseline |
| AnomalyGFM: Graph Foundation Model for Zero/Few-shot Anomaly Detection | KDD 2025 | Zero-shot results, ablation, runtime |
| Deep Graph Anomaly Detection: A Survey and New Perspectives | IEEE TKDE 2025 | Comparison survey |
| A Comprehensive Survey on Graph Anomaly Detection with Deep Learning | IEEE TKDE 2021 | Comparison survey |
| GADBench: Revisiting and Benchmarking Supervised GAD | NeurIPS 2023 D&B | Benchmark reference point |

## Relevance to CMPE 255

GAD is an anomaly and outlier mining task on graph-structured data. The story connects to these course topics:

- **Anomaly and outlier detection:** neighbor-residual scoring in ARC and AnomalyGFM follows the same local-deviation idea as LOF.
- **Dimensionality reduction:** feature space standardization uses PCA and SVD to project graphs with different feature sizes into a shared space.
- **Graph mining:** heterophily, neighborhood aggregation, and subgraph-level anomalies.
- **Evaluation of imbalanced detection:** the AUROC versus AUPRC discussion.

## Summary

Most GAD detectors are trained and tested on one graph, so they fail when the data distribution shifts or when target data is private. The survey sorts the solutions into two routes. **Transfer learning** adapts a source-trained detector to a related target graph. **GAD foundation models** standardize feature spaces and learn graph-agnostic anomaly scores, so that one model can serve unseen graphs, often zero-shot.

![Figure 1. Three GAD paradigms.](figures/fig1_paradigms.png)

*Figure 1. Conventional GAD, transfer learning, and foundation models.*

![Figure 2. Survey taxonomy.](figures/fig2_taxonomy.png)

*Figure 2. Taxonomy of generalizable GAD, redrawn from the survey.*

### Key findings from the deep dive

| Finding | Evidence |
|---|---|
| Neighbor-residual features are the component that transfers | ARC drops below random AUROC on Cora, CiteSeer, and Facebook without its residual encoder |
| Prototype scoring improves zero-shot detection | AnomalyGFM: average AUROC 0.654 vs. 0.585 and AUPRC 0.235 vs. 0.128 against UNPrompt (9 graphs, trained only on Facebook) |
| Generalist detectors run fast | AnomalyGFM inference on YelpChi-all takes 11 s vs. 92–253 s for GAT, BWGNN, AnomalyDAE, and TAM |
| Evaluation protocols change conclusions | ARC reports 60–91% AUROC in its own paper but averages about 0.43 under AnomalyGFM's protocol |

### My two cents

1. The taxonomy is clear, but the survey has no results table. Readers must open each paper to compare methods.
2. Protocol differences change rankings, which supports the survey's call for standard benchmarks.
3. Residual (node minus neighborhood) features look like the real "foundation" of these models.
4. AUPRC near 0.24 means most top alerts are still false positives. Papers should report precision at a fixed alert budget and compare against simple tree-ensemble baselines.

## Repository structure

```
cmpe255-short-story/
├── README.md                  # This file
├── article/
│   └── medium_article.md      # Full article (source of the Medium post)
├── figures/                   # Ten original figures; figures/tables/ holds table images for Medium
├── slides/
│   ├── GAD_Generalization_Short_Story.pptx
│   └── GAD_Generalization_Short_Story.pdf
├── video/
│   ├── video_script.md        # Narration script with timings (about 13 min)
│   └── (video hosted on YouTube)
└── code/
    └── make_figures.py        # Regenerates all figures with matplotlib
```

## Reproducing the figures

```bash
pip install matplotlib numpy
python code/make_figures.py figures
python code/make_tables.py figures/tables
```

All figures were created by the author. Charts plot numbers reported in the cited papers.

## References

1. J. Pan, Y. Zheng, Y. Tan, and Y. Liu, "A Survey of Generalization of Graph Anomaly Detection: From Transfer Learning to Foundation Models," arXiv:2509.06609, 2025.
2. Y. Liu, S. Li, Y. Zheng, Q. Chen, C. Zhang, and S. Pan, "ARC: A Generalist Graph Anomaly Detector with In-Context Learning," *NeurIPS*, 2024.
3. C. Niu, H. Qiao, C. Chen, L. Chen, and G. Pang, "Zero-shot Generalist Graph Anomaly Detection with Unified Neighborhood Prompts," *IJCAI*, 2025.
4. H. Qiao, C. Niu, L. Chen, and G. Pang, "AnomalyGFM: Graph Foundation Model for Zero/Few-shot Anomaly Detection," *ACM SIGKDD*, 2025.
5. H. Qiao, H. Tong, B. An, I. King, C. Aggarwal, and G. Pang, "Deep Graph Anomaly Detection: A Survey and New Perspectives," *IEEE TKDE*, vol. 37, no. 9, 2025.
6. X. Ma et al., "A Comprehensive Survey on Graph Anomaly Detection with Deep Learning," *IEEE TKDE*, 2021.
7. J. Tang, F. Hua, Z. Gao, P. Zhao, and J. Li, "GADBench: Revisiting and Benchmarking Supervised Graph Anomaly Detection," *NeurIPS Datasets and Benchmarks*, 2023.
8. L. Akoglu, H. Tong, and D. Koutra, "Graph-based Anomaly Detection and Description: A Survey," *DMKD*, 2015.
