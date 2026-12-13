# One Detector for Every Graph? How Graph Anomaly Detection Is Learning to Generalize

*A reading of "A Survey of Generalization of Graph Anomaly Detection: From Transfer Learning to Foundation Models" (Pan, Zheng, Tan, and Liu, arXiv:2509.06609, September 2025), with evidence from ARC (NeurIPS 2024), UNPrompt (IJCAI 2025), AnomalyGFM (KDD 2025), GADBench (NeurIPS 2023), and the deep GAD survey of Qiao et al. (IEEE TKDE 2025).*

*Author: Ameya Mathew · CMPE 255 Data Mining, San José State University, Fall 2026*

---

## 1. The problem: a detector that only knows one graph

Fraud rings in payment networks, bot accounts in social platforms, and fake reviewers on e-commerce sites share one property: they are rare objects that behave differently from their neighbors in a graph. Graph anomaly detection (GAD) is the data mining task of finding such nodes, edges, subgraphs, or whole graphs.

Most GAD research follows a simple recipe. Collect one graph, train a detector on it, and evaluate on held-out parts of the same graph. This one-model-for-one-dataset recipe has two practical weaknesses. First, the detector breaks when the data distribution moves, for example when fraudsters change tactics or a bank opens a new product line. Second, it needs a reasonable amount of data, and often labels, from the target graph. In privacy-sensitive settings such as finance and healthcare, the target data may not be available for training at all.

The survey by Pan et al. asks a direct question: how can a GAD model work on graphs it was not trained on? It organizes roughly five years of work into two answers. The first is **transfer learning**, which moves knowledge from a labeled source graph to a related target graph. The second is the **GAD foundation model**, a single "one-for-all" detector trained once and then applied to new graphs, often with zero or a handful of labeled examples. Figure 1 contrasts the three paradigms.

![Figure 1. Three GAD paradigms: (a) conventional, (b) transfer learning, (c) foundation model.](../figures/fig1_paradigms.png)

*Figure 1. Three GAD paradigms. In (a), the detector never leaves its training graph. In (b), source knowledge is adapted to one related target. In (c), one detector serves many unseen graphs and granularities.*

## 2. Why generalization is hard for graphs

Generalization is a familiar topic in computer vision and NLP, where pretrained backbones transfer well. Graphs are harder for three reasons that recur throughout the survey.

**Heterogeneous feature spaces.** A citation graph may describe each node with a 500-dimensional bag-of-words vector, while a transaction graph uses 166 engineered features. There is no shared "pixel" or "token" vocabulary, so a model trained on one graph cannot even read the input of another.

**Different definitions of abnormal.** An anomalous paper in a citation network and a fraudulent account in a review network deviate from normality in different ways. Some anomalies are contextual (odd attributes), some are structural (odd connections), and the mix varies by domain.

**Heterophily.** Fraudsters often connect to many normal users to hide. Their neighborhoods therefore look normal, which weakens the "smooth over neighbors" assumption that standard graph neural networks (GNNs) rely on.

These issues explain why the field moved slowly from single-graph detectors to cross-graph ones, as the timeline in Figure 2 shows.

![Figure 2. Selected milestones in generalizable GAD.](../figures/fig3_timeline.png)

*Figure 2. Selected milestones, from cross-domain transfer (COMMANDER, ACT) to generalist detectors (ARC, UNPrompt, AnomalyGFM).*

## 3. The survey's taxonomy at a glance

The main contribution of the survey is a taxonomy, shown in Figure 3. It splits the field by the paradigm (transfer learning versus foundation model) and then by the technical problem each method solves.

![Figure 3. Taxonomy of generalizable GAD proposed by Pan et al.](../figures/fig2_taxonomy.png)

*Figure 3. Taxonomy of generalizable GAD (redrawn and simplified from the survey). Representative methods appear in parentheses.*

The survey also formalizes three problem settings. Conventional GAD learns a scoring function on one dataset and tests on the same dataset. Transfer learning uses source datasets to improve detection on a target dataset, and it assumes the two share feature semantics and anomaly types. A foundation model is trained on one or many datasets from arbitrary domains and is expected to score samples from unseen datasets, possibly at different granularities (node, edge, or graph). Table 1 summarizes how the settings differ.

*Table 1. Problem settings in generalizable GAD.*

| Setting | Training data | Target access | Granularity | Main assumption |
|---|---|---|---|---|
| Conventional GAD | Target graph | Full | Fixed | Train and test distributions match |
| Transfer learning | Source graph(s) | Unlabeled or few labels | Fixed | Moderate domain gap, aligned features |
| Foundation model | Many graphs, any domain | None, or few-shot context | Any | Anomaly patterns share a graph-agnostic signature |

## 4. Route one: transfer learning

Transfer methods fall into two groups, according to *what* they try to transfer.

**Transferable knowledge learning** tries to learn representations that remain valid across the source and target. Some methods train for robustness without seeing the target at all, either by adding architectural modules (AdaGraph-T3, NSReg, GOODAT) or by augmenting data to simulate shifts such as heterophily (AugAN, HGIF). Other methods have access to unlabeled target data and align the two domains. COMMANDER aligns them implicitly through feature reconstruction, whereas CDFS-GAD and ACT add explicit alignment losses; ACT, for instance, aligns domains in an anomaly-aware, one-class manner.

**Target-specific pattern capturing** accepts that some target behavior cannot be learned from the source. It either injects target information during pre-training (domain discrimination in COMMANDER, centroid alignment in ARMET, domain-specific prompt tokens in CDFS-GAD) or adapts the model at test time. MetaGAD uses meta-learning for few-shot adaptation, and AdaGraph-T3 fine-tunes with pseudo-labels from a local affinity loss.

Table 2 compares the two groups.

*Table 2. Transfer-learning strategies for GAD.*

| Strategy | Needs target data at training? | Representative methods | Strength | Limitation |
|---|---|---|---|---|
| Generalization-centric training | No | AdaGraph-T3, NSReg, AugAN, HGIF | Works when the target is private | Relies on guessed shift types |
| Source–target alignment | Yes (unlabeled) | COMMANDER, ARMET, ACT, CDFS-GAD | Directly reduces domain gap | Needs feature dimensions and semantics to match |
| Target-aware pre-training | Yes | ARMET, GDN, CDFS-GAD | Keeps target-specific cues | Retraining for every new target |
| Test-time fine-tuning | At inference | AdaGraph-T3, MetaGAD, GOODAT | Cheap adaptation | Pseudo-labels can amplify errors |

The survey identifies a shared weakness: every transfer method assumes a moderate domain gap with aligned features and anomaly types. That assumption rarely holds when a bank wants to reuse a detector trained on a social network. This gap motivates the second route.

## 5. Route two: GAD foundation models

A GAD foundation model aims to be trained once and used anywhere. The survey divides the work into two directions.

### 5.1 Cross-granularity models

Real systems need to flag a suspicious account (node), a suspicious transfer (edge), and a suspicious ring (subgraph). Cross-granularity models share knowledge across these levels. UniGAD samples rooted subtrees and uses spectral (Rayleigh quotient) cues to score nodes, edges, and graphs in one model, and UniFORM lifts all tasks to a graph-level formulation. A related line focuses on interpretation: SIGNET extracts a bottleneck subgraph that explains why a whole graph is anomalous.

### 5.2 Cross-scenario models

Cross-scenario models face the harder problem: unseen graphs from unseen domains. The survey breaks them into three design choices.

**Feature space standardization.** Before a model can generalize, it must read every graph in the same coordinates. Figure 4 shows the common pattern: project features to a fixed dimension with PCA or SVD, then normalize them. ARC and AnomalyGFM sort or align dimensions by smoothness with respect to the graph structure, UNPrompt normalizes each coordinate in a way inspired by batch normalization, and GRACE and Wild-GAD use text as a universal pivot by encoding node descriptions with a language model.

![Figure 4. Feature space standardization.](../figures/fig10_feature_alignment.png)

*Figure 4. Feature space standardization maps graphs with different feature dimensions into one space. The dimensions shown are illustrative.*

**Task-agnostic detectors.** These models define an anomaly score that has the same meaning on any graph. ARC compares nodes to a few normal context samples. UNPrompt treats the predictability of a node's latent attributes from its neighborhood as the anomaly signal. AnomalyGFM learns two graph-agnostic prototypes, one normal and one abnormal, and scores nodes by distance to them. TFGAD is training-free and uses SVD reconstruction error, and AD-Agent uses multiple LLM agents to generate detection programs.

**Resource-efficient adaptation.** Two modes dominate: zero-shot inference (UNPrompt, AnomalyGFM) and in-context learning with a few normal examples (ARC, GRACE, AnomalyGFM, AnomalyLLM).

## 6. Inside two representative architectures

The survey is a map, not a benchmark, and it reports no experiments of its own. To understand what the methods achieve, I read the original papers of two foundation models the survey places at the center of the field.

### 6.1 ARC: in-context anomaly detection (NeurIPS 2024)

ARC, from the same research group as the survey, has three modules (Figure 5). A smoothness-based alignment module maps raw features into a shared space. An ego–neighbor residual encoder represents each node by how much it differs from its neighbors, which targets the local inconsistency that anomalies cause. A cross-attentive scorer then compares each test node to a few normal "context" nodes from the target graph. ARC is trained once on PubMed, Flickr, Questions, and YelpChi and tested on eight other graphs without retraining.

![Figure 5. ARC pipeline.](../figures/fig4_arc_pipeline.png)

*Figure 5. ARC pipeline (redrawn from the description in Liu et al., 2024).*

ARC reaches an average rank of 1.5 across the eight test graphs. It scores 87.45% AUROC on Cora and 90.95% on CiteSeer, against roughly 72% and 77% for the best fine-tuned baselines. It does not win everywhere: TAM, a dataset-specific unsupervised method, remains stronger on ACM and Facebook.

**Ablation study.** Figure 6 plots ARC's ablation results. Removing the residual encoder causes the largest drop on most graphs, with AUROC falling below random on Cora (37.44%), CiteSeer (31.52%), and Facebook (20.38%). Removing in-context scoring also pushes most scores toward or below 50%. Removing feature alignment costs less on average but hurts Amazon strongly (80.67% to 64.76%). Weibo is the exception: there, a plain encoder without the residual design scores 97.72%.

![Figure 6. ARC ablation study.](../figures/fig5_arc_ablation.png)

*Figure 6. ARC ablation study (AUROC, %). Data from Liu et al., 2024 (ablation study). The dashed line marks random ranking.*

The authors also varied the number of normal context nodes from 2 to 100. Performance grows with more context but changes little beyond ten nodes, which makes ARC practical: an analyst only needs to confirm about ten normal accounts in a new system.

### 6.2 AnomalyGFM: prototypes for zero-shot detection (KDD 2025)

AnomalyGFM builds on the residual idea and adds two learnable prototypes, one for normal and one for abnormal behavior, aligned with node residual features. It is pre-trained on a single graph (Facebook) and evaluated zero-shot on nine others, including large financial graphs. Figure 7 compares it with UNPrompt, the strongest generalist baseline in that study.

![Figure 7. Zero-shot AUROC, AnomalyGFM versus UNPrompt.](../figures/fig6_zeroshot.png)

*Figure 7. Zero-shot AUROC when both models are trained only on Facebook. Data from Qiao et al., 2025, Table 2.*

Averaged over nine graphs, AnomalyGFM reaches 0.654 AUROC and 0.235 AUPRC, versus 0.585 and 0.128 for UNPrompt. The AUPRC gap matters more than the AUROC gap, because anomalies are rare and AUPRC reflects how many of the top-ranked alerts are true positives. On Amazon-all, AnomalyGFM's AUPRC is 0.682 against 0.243.

**Ablation study.** Figure 8 shows that each design choice adds value. Replacing prototype alignment with a standard binary classifier (BCE) drops average AUROC from 0.656 to 0.522. Aligning on raw features instead of residuals lowers it to 0.590, and AUPRC falls by half.

![Figure 8. AnomalyGFM ablation study.](../figures/fig8_anomalygfm_ablation.png)

*Figure 8. AnomalyGFM ablation study (average over target graphs). Data from Qiao et al., 2025, Table 5.*

**Few-shot and efficiency.** With 1, 5, and 10 labeled normal nodes, AnomalyGFM stays near 0.66 to 0.68 average AUROC (Figure 9). Inference on YelpChi-all takes 11 seconds, compared with 92 to 253 seconds for GAT, BWGNN, AnomalyDAE, and TAM (Figure 10). A model that is trained once and runs fast is attractive for production systems that monitor many graphs.

![Figure 9. Few-shot results.](../figures/fig7_fewshot.png)

*Figure 9. Average AUROC versus number of shots in the AnomalyGFM study. Data from Qiao et al., 2025, Table 3.*

![Figure 10. Inference time.](../figures/fig9_runtime.png)

*Figure 10. Inference time on YelpChi-all. Data from Qiao et al., 2025, Table 9.*

Table 3 places the main generalist detectors side by side.

*Table 3. Comparison of representative GAD foundation models.*

| Model | Venue | Training data | Target supervision | Anomaly signal | Feature alignment |
|---|---|---|---|---|---|
| ARC | NeurIPS 2024 | 4 graphs | ~10 normal nodes (in-context) | Residual vs. context nodes | Smoothness-based sorting |
| UNPrompt | IJCAI 2025 | 1 graph | None (zero-shot) | Latent attribute predictability | Coordinate-wise normalization |
| AnomalyGFM | KDD 2025 | 1 graph | None or few-shot | Distance to normal/abnormal prototypes | Residual-based alignment |
| TFGAD | (survey ref.) | None | None | SVD reconstruction error | Training-free |

## 7. How this survey fits among other GAD surveys

Several surveys already cover GAD, so it is fair to ask what this one adds. Table 4 compares it with three well-known references.

*Table 4. Positioning among GAD surveys and benchmarks.*

| Work | Year / venue | Focus | Covers generalization? |
|---|---|---|---|
| Akoglu, Tong, Koutra | 2015, DMKD | Classical graph-based anomaly detection | No |
| Ma et al. | 2021, IEEE TKDE | Deep GAD by anomaly type (node, edge, subgraph, graph) | No |
| Qiao et al. | 2025, IEEE TKDE | Deep GAD by GNN backbone, proxy task, and anomaly measure | Briefly, as an open problem |
| GADBench (Tang et al.) | 2023, NeurIPS D&B | Supervised GAD benchmark, 29 models, 10 datasets | No |
| **Pan et al. (this survey)** | 2025, arXiv | Transfer learning and foundation models | **Yes, the main topic** |

The older surveys organize methods by anomaly type or GNN design, and all of them assume a single training graph. Qiao et al. list generalist detection as a future direction; Pan et al. take that direction as their whole subject. GADBench adds a sobering reference point: tree ensembles on neighbor-aggregated features beat specialized GNNs in the supervised setting. Any foundation model must therefore justify itself against cheap baselines, not only against other GNNs.

## 8. Open challenges named by the survey

The authors close with five directions:

1. **Theory of transferability.** Only one cited work studies when transfer helps, and it uses heuristic data selection.
2. **Unified evaluation protocols.** Papers use different source graphs, target graphs, and shot counts, so numbers are rarely comparable.
3. **Truly universal foundation models.** This requires larger, more diverse pre-training corpora and evidence that GAD models follow scaling laws.
4. **Human-in-the-loop detection.** Analyst feedback, labeling, and error correction are largely absent from current methods.
5. **Efficient fine-tuning.** Adaptation methods that suit graphs, rather than borrowed from NLP, remain underexplored.

## 9. My two cents

**The taxonomy is useful, but the survey leaves the reader without numbers.** Pan et al. describe architectures well but provide no comparison table of results. A practitioner who wants to pick a method has to open each original paper, which is the task I did for Sections 6.1 and 6.2. Even a small table of reported AUROC values, with their protocols, would make the survey more actionable.

**The evaluation problem is visible in the data.** In ARC's own paper, ARC reaches AUROC values between 60% and 91%. In the AnomalyGFM paper, under a different protocol (training only on Facebook), ARC averages about 0.43 AUROC, below random. Both results can be correct; they answer different questions. This gap supports the survey's call for standard protocols more strongly than any argument in the text itself, and I would have liked the authors to show it explicitly.

**Residual features look like the real "foundation."** Both ARC and AnomalyGFM rely on the difference between a node and its neighbors, and both ablations show the largest losses when that residual is removed. This suggests that the transferable knowledge in GAD is less about learned weights and more about a well-chosen, domain-independent anomaly measure. In data mining terms, it is a return to local outlier reasoning (the intuition behind LOF), now implemented with GNNs.

**AUROC alone overstates progress.** Average zero-shot AUROC of 0.65 is a clear improvement over 0.58, but it is far from deployable. AUPRC values around 0.24 mean that most top-ranked alerts are still false positives. Future papers should report precision at a fixed alert budget, which is the metric a fraud team actually works with.

**Simple baselines deserve a seat.** Given the GADBench finding on tree ensembles, I would like to see foundation models compared with an XGBoost model trained on a small labeled sample of the target graph. If ten labeled nodes are available, that baseline is cheap and may be competitive.

## 10. Takeaways

- Conventional GAD trains one detector per graph and fails under distribution shift or missing target data.
- Transfer learning adapts a source-trained detector to one target but assumes aligned features and a small domain gap.
- GAD foundation models standardize feature spaces and define graph-agnostic anomaly scores so that a single model can serve unseen graphs, often zero-shot.
- Ablations in ARC and AnomalyGFM point to neighbor-residual features as the most important component.
- The field still lacks standard evaluation protocols, theory, and convincing comparisons with simple baselines.

## References

1. J. Pan, Y. Zheng, Y. Tan, and Y. Liu, "A Survey of Generalization of Graph Anomaly Detection: From Transfer Learning to Foundation Models," arXiv:2509.06609, 2025.
2. Y. Liu, S. Li, Y. Zheng, Q. Chen, C. Zhang, and S. Pan, "ARC: A Generalist Graph Anomaly Detector with In-Context Learning," in *Proc. NeurIPS*, 2024.
3. C. Niu, H. Qiao, C. Chen, L. Chen, and G. Pang, "Zero-shot Generalist Graph Anomaly Detection with Unified Neighborhood Prompts," in *Proc. IJCAI*, 2025, pp. 3226–3234.
4. H. Qiao, C. Niu, L. Chen, and G. Pang, "AnomalyGFM: Graph Foundation Model for Zero/Few-shot Anomaly Detection," in *Proc. ACM SIGKDD*, 2025, pp. 2326–2337.
5. H. Qiao, H. Tong, B. An, I. King, C. Aggarwal, and G. Pang, "Deep Graph Anomaly Detection: A Survey and New Perspectives," *IEEE TKDE*, vol. 37, no. 9, pp. 5106–5126, 2025.
6. X. Ma, J. Wu, S. Xue, J. Yang, C. Zhou, Q. Z. Sheng, H. Xiong, and L. Akoglu, "A Comprehensive Survey on Graph Anomaly Detection with Deep Learning," *IEEE TKDE*, 2021.
7. J. Tang, F. Hua, Z. Gao, P. Zhao, and J. Li, "GADBench: Revisiting and Benchmarking Supervised Graph Anomaly Detection," in *Proc. NeurIPS Datasets and Benchmarks Track*, 2023.
8. L. Akoglu, H. Tong, and D. Koutra, "Graph-based Anomaly Detection and Description: A Survey," *Data Mining and Knowledge Discovery*, 2015.

*All figures were created by the author. Figures 6 to 10 plot numbers reported in the cited papers.*
