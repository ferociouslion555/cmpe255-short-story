import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, textwrap, sys
OUT=sys.argv[1]
plt.rcParams.update({"font.family":"DejaVu Serif","font.size":11,"savefig.dpi":200,"savefig.facecolor":"white"})
def table(name, cols, rows, widths, title):
    wrapc=[max(6,int((w-0.2)*7.6)) for w in widths]
    def wrap(t,i): return "\n".join(textwrap.wrap(t,wrapc[i],break_long_words=False)) or t
    cells=[[wrap(c,i) for i,c in enumerate(r)] for r in rows]
    hdr=[wrap(c,i) for i,c in enumerate(cols)]
    lines=[max(c.count("\n")+1 for c in r) for r in [hdr]+cells]
    H=sum(l*0.25+0.16 for l in lines); W=sum(widths)
    f,ax=plt.subplots(figsize=(W,H+0.5)); ax.axis("off"); ax.set_xlim(0,W); ax.set_ylim(0,H)
    y=H
    for r,(row,l) in enumerate(zip([hdr]+cells,lines)):
        h=l*0.25+0.16; x=0
        for i,c in enumerate(row):
            ax.text(x+0.08,y-0.09,c,va="top",ha="left",fontsize=10.5,weight="bold" if r==0 else "normal")
            x+=widths[i]
        y-=h
        ax.plot([0,W],[y,y],color="#111",lw=1.2 if r==0 or r==len(cells) else 0.4)
    ax.plot([0,W],[H,H],color="#111",lw=1.2)
    ax.set_title(title,loc="left",fontsize=11.5,style="italic",pad=8)
    f.savefig(f"{OUT}/{name}.png",bbox_inches="tight",pad_inches=0.15); plt.close(f)

table("table1_problem_settings",["Setting","Training data","Target access","Granularity","Main assumption"],
 [["Conventional GAD","Target graph","Full","Fixed","Train and test distributions match"],
  ["Transfer learning","Source graph(s)","Unlabeled or few labels","Fixed","Moderate domain gap, aligned features"],
  ["Foundation model","Many graphs, any domain","None, or few-shot context","Any","Anomaly patterns share a graph-agnostic signature"]],
 [1.9,1.9,2.0,1.5,2.9],"Table 1. Problem settings in generalizable GAD.")
table("table2_transfer_strategies",["Strategy","Needs target data at training?","Representative methods","Strength","Limitation"],
 [["Generalization-centric training","No","AdaGraph-T3, NSReg, AugAN, HGIF","Works when the target is private","Relies on guessed shift types"],
  ["Source–target alignment","Yes (unlabeled)","COMMANDER, ARMET, ACT, CDFS-GAD","Directly reduces domain gap","Needs feature dimensions and semantics to match"],
  ["Target-aware pre-training","Yes","ARMET, GDN, CDFS-GAD","Keeps target-specific cues","Retraining for every new target"],
  ["Test-time fine-tuning","At inference","AdaGraph-T3, MetaGAD, GOODAT","Cheap adaptation","Pseudo-labels can amplify errors"]],
 [2.4,1.8,2.3,1.9,2.2],"Table 2. Transfer-learning strategies for GAD.")
table("table3_foundation_models",["Model","Venue","Training data","Target supervision","Anomaly signal","Feature alignment"],
 [["ARC","NeurIPS 2024","4 graphs","~10 normal nodes (in-context)","Residual vs. context nodes","Smoothness-based sorting"],
  ["UNPrompt","IJCAI 2025","1 graph","None (zero-shot)","Latent attribute predictability","Coordinate-wise normalization"],
  ["AnomalyGFM","KDD 2025","1 graph","None or few-shot","Distance to normal/abnormal prototypes","Residual-based alignment"],
  ["TFGAD","(survey ref.)","None","None","SVD reconstruction error","Training-free"]],
 [1.6,1.3,1.4,2.0,2.3,2.0],"Table 3. Comparison of representative GAD foundation models.")
table("table4_survey_positioning",["Work","Year / venue","Focus","Covers generalization?"],
 [["Akoglu, Tong, Koutra","2015, DMKD","Classical graph-based anomaly detection","No"],
  ["Ma et al.","2021, IEEE TKDE","Deep GAD by anomaly type (node, edge, subgraph, graph)","No"],
  ["Qiao et al.","2025, IEEE TKDE","Deep GAD by GNN backbone, proxy task, and anomaly measure","Briefly, as an open problem"],
  ["GADBench (Tang et al.)","2023, NeurIPS D&B","Supervised GAD benchmark, 29 models, 10 datasets","No"],
  ["Pan et al. (this survey)","2025, arXiv","Transfer learning and foundation models","Yes, the main topic"]],
 [2.2,1.8,3.8,2.4],"Table 4. Positioning among GAD surveys and benchmarks.")
print("ok")
