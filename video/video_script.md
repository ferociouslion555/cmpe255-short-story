# Video Script (target length: about 12 minutes)

Read at a natural pace of about 130 words per minute. Timings are estimates; pause on chart slides so viewers can read the figure.

| Slide | Title | Est. time |
|---|---|---|
| 1 |  | 0:55 |
| 2 |  | 0:56 |
| 3 |  | 0:50 |
| 4 |  | 0:39 |
| 5 |  | 0:46 |
| 6 |  | 0:40 |
| 7 |  | 0:47 |
| 8 |  | 0:53 |
| 9 |  | 0:57 |
| 10 |  | 0:44 |
| 11 |  | 0:43 |
| 12 |  | 0:45 |
| 13 |  | 0:44 |
| 14 |  | 0:36 |
| 15 |  | 1:13 |
| 16 |  | 0:45 |
| 17 |  | 0:25 |
| | **Total** | **13:18** |

## Slide 1: 

Hi, I'm Ameya Mathew, and this is my short story for CMPE 255. My topic is graph anomaly detection, and specifically how detectors can generalize to graphs they were never trained on. The main paper is a September 2025 survey by Pan, Zheng, Tan, and Liu from Griffith University and UNSW, titled 'A Survey of Generalization of Graph Anomaly Detection: From Transfer Learning to Foundation Models.' I also bring in results from ARC at NeurIPS 2024, UNPrompt at IJCAI 2025, AnomalyGFM at KDD 2025, the GADBench benchmark, and the deep GAD survey by Qiao and colleagues in IEEE TKDE. I'll cover the problem, the survey's taxonomy, two architectures in detail with their ablation studies, and then my own opinions.

## Slide 2: 

Graph anomaly detection, or GAD, finds rare nodes, edges, subgraphs, or whole graphs that deviate from normal behavior: fraud rings in payment networks, bots on social platforms, fake reviewers. The usual recipe, shown on the left, trains a detector on one graph and tests it on that same graph. That breaks in two cases. When the distribution shifts, for example when fraudsters change tactics, the model degrades. And when the target graph is private or unlabeled, as in banking, we cannot train on it at all. The survey studies two answers. Transfer learning, in the middle, adapts a source-trained detector to one related target. Foundation models, on the right, train one detector that serves many unseen graphs and even different granularities.

## Slide 3: 

Why is this harder than in vision or language? Three reasons recur in the survey. First, there is no shared input vocabulary. A citation graph might describe nodes with hundreds of bag-of-words features, while a transaction graph uses a different set of engineered features. A model trained on one cannot even read the other. Second, 'abnormal' means different things in different domains. Some anomalies are odd attributes, others are odd connections. Third, heterophily. Fraudsters connect to many normal users to blend in, so their neighborhoods look normal, which weakens the smoothing assumption that standard GNNs depend on. Every method we'll see attacks one or more of these three problems.

## Slide 4: 

Here is a short timeline of the work I'll discuss. Early work like COMMANDER in 2021 and ACT in 2023 transferred detectors from one source domain to one target. GADBench in 2023 benchmarked supervised GAD and found that tree ensembles with neighbor aggregation can beat specialized GNNs, which is a useful reality check. From 2024 the field shifts to generalist detectors: ARC at NeurIPS 2024, then UNPrompt and AnomalyGFM in 2025. The survey, released in September 2025, organizes all of this into one framework.

## Slide 5: 

This is the core contribution of the survey, a two-level taxonomy that I redrew and simplified. On the left, transfer learning splits into transferable knowledge learning, which tries to learn representations valid in both domains, and target-specific pattern capturing, which accepts that some target behavior must be learned from the target itself. On the right, foundation models split into cross-granularity models, which handle nodes, edges, and graphs in one model, and cross-scenario models, which handle unseen graphs from unseen domains. Cross-scenario models have three ingredients: feature standardization, a task-agnostic detector, and resource-efficient adaptation such as zero-shot or in-context learning.

## Slide 6: 

The survey formalizes three settings. Conventional GAD trains and tests on the same dataset. Transfer learning uses source datasets to help a target dataset, but it assumes a moderate domain gap: aligned feature dimensions, shared semantics, and similar anomaly types. Foundation models drop that assumption: they train on one or many graphs from any domain and must score samples from unseen datasets, possibly at a different granularity. The last column is the key one. Each step relaxes an assumption, and each relaxation makes the problem harder.

## Slide 7: 

Transfer methods differ in what they transfer. Generalization-centric training never sees the target. It adds robust modules, as in AdaGraph-T3 and NSReg, or augments data to simulate shifts like heterophily, as in AugAN. Source-target alignment uses unlabeled target data: COMMANDER aligns implicitly through reconstruction, while ACT and CDFS-GAD add explicit alignment losses. Target-aware pre-training injects target cues during training, and test-time fine-tuning adapts at inference, for example MetaGAD with meta-learning. The survey names one shared weakness: all of them assume aligned features and a small domain gap, which rarely holds when you want to reuse a social-network detector inside a bank.

## Slide 8: 

Foundation models aim to train once and run anywhere. Cross-granularity models like UniGAD and UniFORM score nodes, edges, and graphs in one model, and SIGNET explains graph-level anomalies by extracting a bottleneck subgraph. Cross-scenario models face unseen domains. Their first job is feature standardization, shown in the figure: project every graph to a fixed dimension with PCA or SVD, then normalize, for example by smoothness in ARC or coordinate-wise in UNPrompt. GRACE and Wild-GAD take a different route and use text encoded by a language model as a universal pivot. The second job is a task-agnostic score: ARC compares nodes to normal context nodes, UNPrompt uses neighborhood predictability, and AnomalyGFM uses normal and abnormal prototypes.

## Slide 9: 

The survey has no experiments of its own, so I read two of the central papers. ARC comes from the same group as the survey. It has three modules. Smoothness-based alignment maps any graph's features into a shared space. An ego-neighbor residual encoder represents each node by how much it differs from its neighbors. A cross-attentive scorer compares each test node with a few normal context nodes from the target graph. ARC is trained once on PubMed, Flickr, Questions, and YelpChi and tested on eight different graphs without retraining. It reaches an average rank of 1.5, with about 87 and 91 percent AUROC on Cora and CiteSeer. It does not win everywhere: TAM, a dataset-specific method, is still stronger on ACM and Facebook.

## Slide 10: 

This is ARC's ablation study. The dark bars are the full model. Removing the residual encoder causes the largest damage: AUROC drops below random on Cora, CiteSeer, and Facebook, down to about 20 percent on Facebook. Removing in-context scoring also pushes most results to around 50 percent. Removing feature alignment costs less on average, but on Amazon it drops from about 81 to 65. Weibo is the interesting exception, where a plain encoder actually scores about 98. The lesson is that the residual, the difference between a node and its neighborhood, is the part that transfers.

## Slide 11: 

AnomalyGFM builds on the residual idea and adds two learnable prototypes, one normal and one abnormal, aligned with residual features. It is trained only on Facebook and applied zero-shot to nine other graphs. Against UNPrompt, the strongest generalist baseline in that paper, it improves average AUROC from 0.585 to 0.654. The bigger gain is in AUPRC, from 0.128 to 0.235. AUPRC matters more here, because anomalies are rare and AUPRC reflects how many top alerts are real. UNPrompt still wins on Tolokers, and a plain GCN is better on Elliptic, which the authors acknowledge.

## Slide 12: 

On the left is the AnomalyGFM ablation. Replacing prototype alignment with an ordinary binary classifier drops average AUROC from 0.66 to 0.52. Aligning on raw features instead of residuals gives 0.59, and AUPRC falls by half. Again the residual design matters most. On the right is inference time on YelpChi-all. AnomalyGFM takes 11 seconds, compared with roughly 90 to 250 seconds for GAT, BWGNN, AnomalyDAE, and TAM. Training is slightly slower than UNPrompt, but you train once. In the paper's few-shot experiments, with 1 to 10 labeled normal nodes, AnomalyGFM stays around 0.66 to 0.68 average AUROC.

## Slide 13: 

How does this survey compare with existing ones? Akoglu, Tong, and Koutra covered classical graph-based detection in 2015. Ma and colleagues organized deep GAD by anomaly type in 2021. Qiao and colleagues, in IEEE TKDE 2025, organized it by GNN backbone, proxy task, and anomaly measure, and they list generalist detection as an open problem. Pan and colleagues take that open problem as their entire subject, so the two surveys complement each other. GADBench is not a survey, but it is an important reference point: in supervised GAD, tree ensembles with neighbor aggregation beat specialized GNNs.

## Slide 14: 

The survey ends with five directions. First, theory: almost nothing explains when transfer helps; only one cited work touches it, using heuristic data selection. Second, unified evaluation protocols, because papers use different source graphs, targets, and shot counts. Third, truly universal foundation models, which need larger and more diverse pre-training data and evidence of scaling laws. Fourth, human-in-the-loop detection, where analysts give feedback and correct errors. Fifth, efficient fine-tuning methods designed for graphs rather than borrowed from NLP.

## Slide 15: 

Now my own opinions. One: the taxonomy is useful, but the survey gives no numbers, so a practitioner has to open every original paper, which is what I did. Two: the evaluation problem shows up in the data itself. In its own paper ARC scores between 60 and 91 percent AUROC. In the AnomalyGFM paper, under a different protocol, ARC averages about 0.43, below random. Both can be right; they answer different questions. That is the strongest argument for standard protocols, and I wish the survey showed it. Three: residual features look like the real foundation. Both ablations show the biggest loss when the residual is removed, which is basically local outlier reasoning, like LOF, implemented with GNNs. Four: an average AUPRC of 0.24 means most top alerts are still false positives. I would report precision at a fixed alert budget, and compare against a simple XGBoost baseline trained on a few target labels, given what GADBench found.

## Slide 16: 

To wrap up. Conventional GAD builds one detector per graph and fails under distribution shift or when target data is unavailable. Transfer learning helps across related domains but assumes aligned features. Foundation models such as ARC, UNPrompt, and AnomalyGFM standardize feature spaces and use graph-agnostic anomaly scores, so one model can serve unseen graphs, often zero-shot. Across the ablations, neighbor residuals are the component that transfers. And the field still needs standard evaluation protocols, theory, and honest comparisons with simple baselines. The Medium article, figures, and these slides are linked in my GitHub repository. Thank you for watching.

## Slide 17: 

These are the references used in the article and the slides. All figures were created by me; the charts plot numbers reported in the cited papers.
