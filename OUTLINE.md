# Article, Slide, and Video Outline

Paper: Pan et al., "A Survey of Generalization of Graph Anomaly Detection: From Transfer Learning to Foundation Models," arXiv:2509.06609 (ICKG 2025).

This file is a reading and planning guide. It lists what the paper covers and where to find it. The rubric requires the Medium article to be written in your own words without AI, so use these notes to decide what to read and in what order, then write each section yourself.

---

## 1. What the paper contains (and what it lacks)

| Aspect | In the survey? | Where to get it instead |
|---|---|---|
| Taxonomy and method categories | Yes, Sections II–IV | — |
| Paradigm diagrams | Yes, Figs. 1–5 | — |
| Results tables / numbers | No | Original method papers (ARC, AnomalyGFM, UniGAD) |
| Datasets | Mentioned only by benchmark name | BOND, GADBench, PyGOD documentation |
| Metrics (AUROC, AUPRC) | Not defined | GADBench, ARC, AnomalyGFM papers |
| Ablation studies | No | ARC and AnomalyGFM papers |
| Open challenges | Yes, Section V | — |

The rubric asks for architecture, ablation studies, and metrics, and allows content from additional papers. Plan to read two or three method papers alongside the survey.

---

## 2. Paper section map

| Section | Topic | Key idea to capture |
|---|---|---|
| I | Introduction | Why same-distribution GAD fails under distribution shift and label scarcity |
| II | Problem formulation | Three settings: conventional GAD, transfer learning GAD, foundation-model GAD (Fig. 1) |
| III-A | Transferable knowledge learning | Learning features that carry across domains; with or without target data (Fig. 2) |
| III-B | Target-specific pattern capturing | Adapting to the target via pre-training tasks or test-time fine-tuning (Fig. 3) |
| IV-A | Cross-granularity foundation models | One model for node, edge, and graph anomalies; UniGAD's subtree sampling (Fig. 4) |
| IV-B | Cross-scenario foundation models | One model across datasets; feature standardization, task-agnostic scoring, zero/few-shot use (Fig. 5) |
| V | Challenges | Theory of transfer, evaluation protocols, universal models, human-in-the-loop |

---

## 3. Suggested Medium article structure (about 1,500–2,500 words)

1. **Hook.** One concrete scenario, such as a fraud model trained on one platform failing on another.
2. **Background.** What a graph anomaly is; node, edge, subgraph, and graph-level anomalies. One original diagram.
3. **The generalization problem.** Distribution shift and label scarcity; Fig. 1 as the anchor (credited).
4. **Route 1: Transfer learning.** The two sub-strategies, with one example method each.
5. **Route 2: Foundation models.** Cross-granularity versus cross-scenario; explain ARC or AnomalyGFM at the architecture level.
6. **Numbers and ablations.** Results and ablation findings from the method papers you read, presented as a table.
7. **Comparison table.** Your own table contrasting conventional GAD, transfer learning, and foundation models (data needs, labels, adaptation cost, granularity).
8. **Open problems.** The four challenges from Section V.
9. **Your take.** Your own assessment: which direction looks most practical, and what you would test first.
10. **References.**

---

## 4. Slide deck plan (12–15 slides, about 1 minute each)

| # | Slide | Visual |
|---|---|---|
| 1 | Title, name, course | — |
| 2 | Motivation: fraud and spam on graphs | Simple example graph with one anomalous node |
| 3 | Types of graph anomalies | Node / edge / subgraph / graph panel |
| 4 | Why conventional GAD does not generalize | Train/test distribution sketch |
| 5 | Three learning paradigms | Fig. 1 (credited) |
| 6 | Taxonomy overview | Your own tree diagram |
| 7 | Transferable knowledge learning | Fig. 2 |
| 8 | Target-specific pattern capturing | Fig. 3 |
| 9 | Cross-granularity foundation models | Fig. 4 |
| 10 | Cross-scenario foundation models | Fig. 5 |
| 11 | Case study: ARC or AnomalyGFM architecture | Architecture diagram |
| 12 | Results and ablations | Table from the method paper |
| 13 | Paradigm comparison | Your comparison table |
| 14 | Open challenges | Four-point list |
| 15 | Takeaways and your view | — |

---

## 5. Additional papers to read

Confirm each venue on its arXiv page before citing.

| Paper | Use in the article |
|---|---|
| ARC (Liu et al.) | Cross-scenario foundation model; few-shot in-context detection; architecture and ablations |
| AnomalyGFM | Zero-/few-shot GAD foundation model; prototype-based scoring; results tables |
| UniGAD | Cross-granularity model; node/edge/graph unification |
| GADBench | Supervised GAD benchmark; standard metrics (AUROC, AUPRC, Rec@K) |
| BOND | Unsupervised node-level GAD benchmark |

---

## 6. Video plan (10–15 minutes)

- Record over the slide deck with Zoom or OBS.
- Spend about 1 minute per slide; slow down on slides 9–12.
- Upload to the repo under `video/`. GitHub rejects files over 100 MB, so either compress the file or upload to YouTube and add the link to `video/README.md`.
