import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np, sys
OUT = sys.argv[1]
plt.rcParams.update({"font.family":"DejaVu Serif","font.size":11,"axes.spines.top":False,
  "axes.spines.right":False,"savefig.dpi":200,"savefig.facecolor":"white","axes.edgecolor":"#222",
  "hatch.linewidth":0.8})
K="#111"; G1="#ffffff"; G2="#d9d9d9"; G3="#8c8c8c"

def box(ax,x,y,w,h,t,fc="white",fs=10,bold=False,ls="-"):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=0.08",fc=fc,ec=K,lw=1.1,ls=ls))
    ax.text(x+w/2,y+h/2,t,ha="center",va="center",fontsize=fs,weight="bold" if bold else "normal",wrap=True)
def arr(ax,x1,y1,x2,y2,ls="-"):
    ax.annotate("",xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle="-|>",color=K,lw=1.1,ls=ls))
def blank(w,h):
    f,ax=plt.subplots(figsize=(w,h)); ax.set_xlim(0,w); ax.set_ylim(0,h); ax.axis("off"); return f,ax

# Fig 1: three paradigms
f,ax=blank(12,4.6)
titles=["(a) Conventional GAD","(b) Transfer learning","(c) GAD foundation model"]
for i,t in enumerate(titles):
    x0=0.3+i*4; ax.text(x0+1.7,4.3,t,ha="center",weight="bold",fontsize=12)
# a
box(ax,0.5,3.0,3.0,0.8,"Train on graph A"); box(ax,0.5,1.6,3.0,0.8,"Detector f_A"); box(ax,0.5,0.2,3.0,0.8,"Test on graph A only")
arr(ax,2,3.0,2,2.45); arr(ax,2,1.6,2,1.05)
# b
box(ax,4.3,3.0,1.45,0.8,"Source\ngraph(s)",fs=9); box(ax,6.05,3.0,1.45,0.8,"Target\ngraph",fs=9,ls="--")
box(ax,4.5,1.6,2.8,0.8,"Adapted detector"); box(ax,4.5,0.2,2.8,0.8,"Test on target graph")
arr(ax,5.0,3.0,5.5,2.45); arr(ax,6.8,3.0,6.3,2.45,ls="--"); arr(ax,5.9,1.6,5.9,1.05)
# c
for j,l in enumerate(["G1","G2","…","Gn"]):
    box(ax,8.4+j*0.8,3.0,0.65,0.8,l,fs=9)
box(ax,8.4,1.6,3.1,0.8,"One-for-all detector f*",bold=True)
for j,l in enumerate(["New\ngraph X","New\ngraph Y","Edges /\ngraphs"]):
    box(ax,8.4+j*1.06,0.1,0.98,0.95,l,fs=8.5)
arr(ax,9.95,3.0,9.95,2.45)
for j in range(3): arr(ax,9.95,1.6,8.9+j*1.06,1.07)
ax.text(6.05,-0.25,"Dashed: target data used during adaptation (if available)",fontsize=8.5,ha="center",style="italic")
f.savefig(f"{OUT}/fig1_paradigms.png",bbox_inches="tight"); plt.close(f)

# Fig 2: taxonomy
f,ax=blank(12.5,6.4)
box(ax,4.25,5.6,4.0,0.65,"Generalization of GAD",fc=G2,fs=12,bold=True)
box(ax,0.6,4.4,4.6,0.6,"Transfer learning for GAD",bold=True)
box(ax,7.3,4.4,4.6,0.6,"GAD foundation models",bold=True)
arr(ax,6.25,5.6,2.9,5.05); arr(ax,6.25,5.6,9.6,5.05)
L2=[(0.1,"Transferable knowledge\nlearning"),(3.05,"Target-specific pattern\ncapturing"),(6.6,"Cross-granularity"),(9.55,"Cross-scenario")]
leaves=[["Generalization-centric training\n(AdaGraph-T3, NSReg, AugAN)","Source–target alignment\n(COMMANDER, ACT, CDFS-GAD)"],
        ["Target-aware pre-training\n(ARMET, GDN, CDFS-GAD)","Test-time fine-tuning\n(AdaGraph-T3, MetaGAD, GOODAT)"],
        ["Knowledge sharing\n(BOURNE, UniGAD, UniFORM)","Hierarchical interpretation\n(SIGNET, GRAM, ASD-HC)"],
        ["Feature standardization\n(GUDI, UNPrompt, GRACE)","Task-agnostic detector\n(ARC, AnomalyGFM, TFGAD)","Resource-efficient adaptation\n(zero-shot, in-context)"]]
for k,(x,t) in enumerate(L2):
    box(ax,x,3.15,2.85,0.75,t,fs=9.5,fc="#f2f2f2")
    px=2.9 if k<2 else 9.6; arr(ax,px,4.4,x+1.42,3.95)
    for m,lt in enumerate(leaves[k]):
        y=2.0-m*0.95; box(ax,x,y,2.85,0.78,lt,fs=7.8)
        if m==0: arr(ax,x+1.42,3.15,x+1.42,y+0.8)
        else: arr(ax,x+1.42,y+0.95+0.0,x+1.42,y+0.8)
f.savefig(f"{OUT}/fig2_taxonomy.png",bbox_inches="tight"); plt.close(f)

# Fig 3: timeline
f,ax=plt.subplots(figsize=(11,2.8)); ax.axis("off")
ev=[(2021,"COMMANDER\n(TNNLS)"),(2023,"ACT\n(AAAI)"),(2023.9,"GADBench\n(NeurIPS)"),(2024.1,"GOODAT\n(AAAI)"),(2024.9,"ARC\n(NeurIPS)"),
    (2025.5,"UNPrompt (IJCAI)\nAnomalyGFM (KDD)"),(2025.7,"This survey\n(arXiv, Sep.)")]
ax.plot([2020.6,2026.0],[0,0],color=K,lw=1.2)
for yr in range(2021,2026): ax.plot([yr,yr],[-0.06,0.06],color=K,lw=1); ax.text(yr,-0.28,str(yr),ha="center",fontsize=10)
for i,(x,t) in enumerate(ev):
    up=1 if i%2==0 else -1; y=0.55 if up>0 else -0.72
    ax.plot([x,x],[0,y*0.7],color=K,lw=0.8,ls=":"); ax.plot(x,0,"o",ms=7,mfc="white",mec=K)
    ax.text(x,y,t,ha="center",va="center",fontsize=9)
ax.text(2021.9,0.95,"transfer learning era  →",fontsize=9,style="italic"); ax.text(2024.5,-1.0,"foundation-model era  →",fontsize=9,style="italic")
ax.set_ylim(-1.15,1.15); ax.set_xlim(2020.5,2026.1)
f.savefig(f"{OUT}/fig3_timeline.png",bbox_inches="tight"); plt.close(f)

# Fig 4: ARC pipeline
f,ax=blank(12,3.2)
box(ax,0.1,1.1,1.9,1.1,"Graph from\nany domain\n(d features)",fs=9)
box(ax,2.5,1.1,2.4,1.1,"Smoothness-based\nfeature alignment\n→ shared d' space",fs=9)
box(ax,5.4,1.1,2.4,1.1,"Ego–neighbor\nresidual encoder\n(h_v − mean of N(v))",fs=9)
box(ax,8.3,1.1,2.4,1.1,"Cross-attentive\nin-context scorer",fs=9)
box(ax,8.3,2.55,2.4,0.55,"k normal context nodes",fs=8.5,ls="--")
box(ax,11.0,1.3,0.9,0.7,"Score",fs=9,bold=True)
arr(ax,2.0,1.65,2.5,1.65); arr(ax,4.9,1.65,5.4,1.65); arr(ax,7.8,1.65,8.3,1.65); arr(ax,10.7,1.65,11.0,1.65); arr(ax,9.5,2.55,9.5,2.2,ls="--")
ax.text(6,0.45,"Trained once on PubMed, Flickr, Questions, YelpChi  ·  applied to 8 unseen graphs without retraining",ha="center",fontsize=9,style="italic")
f.savefig(f"{OUT}/fig4_arc_pipeline.png",bbox_inches="tight"); plt.close(f)

def hbar(ax,groups,series,names,hatches,fcs,ylabel,ylim=None):
    n=len(series); w=0.8/n; x=np.arange(len(groups))
    for i,(s,nm) in enumerate(zip(series,names)):
        ax.bar(x+(i-(n-1)/2)*w,s,w*0.92,label=nm,fc=fcs[i],ec=K,lw=0.8,hatch=hatches[i])
    ax.set_xticks(x); ax.set_xticklabels(groups); ax.set_ylabel(ylabel)
    if ylim: ax.set_ylim(*ylim)
    ax.legend(frameon=False,ncol=n,loc="upper center",bbox_to_anchor=(0.5,1.13),fontsize=9.5)

# Fig 5: ARC ablation
ds=["Cora","CiteSeer","ACM","BlogC.","Facebook","Weibo","Reddit","Amazon"]
full=[87.45,90.95,79.88,74.76,67.56,88.85,60.04,80.67]; woA=[80.65,83.35,79.29,73.86,62.80,89.69,54.60,64.76]
woR=[37.44,31.52,61.83,49.30,20.38,97.72,52.94,50.15]; woC=[47.39,53.98,54.24,60.46,48.86,42.84,51.03,69.02]
f,ax=plt.subplots(figsize=(11,4))
hbar(ax,ds,[full,woA,woR,woC],["ARC (full)","w/o feature alignment","w/o residual encoder","w/o in-context scoring"],["","///","...","xx"],["#444",G1,G1,G1],"AUROC (%)",(0,105))
ax.axhline(50,color=K,lw=0.8,ls="--"); ax.text(-0.55,51.5,"random (50)",fontsize=8.5,ha="left")
f.savefig(f"{OUT}/fig5_arc_ablation.png",bbox_inches="tight"); plt.close(f)

# Fig 6: zero-shot AnomalyGFM vs UNPrompt
ds2=["Reddit","Amazon","Disney","Amazon-all","YelpChi-all","Tolokers","Question","Elliptic","T-Finance","Avg."]
ag=[.5974,.8417,.6751,.9032,.5791,.5843,.5280,.6195,.5614,.6544]; up=[.5337,.7525,.6412,.7962,.5558,.6853,.4757,.5901,.2318,.5847]
f,ax=plt.subplots(figsize=(11,4))
hbar(ax,ds2,[ag,up],["AnomalyGFM","UNPrompt"],["","///"],["#444",G1],"Zero-shot AUROC",(0,1.0))
ax.axhline(0.5,color=K,lw=0.8,ls="--"); plt.setp(ax.get_xticklabels(),rotation=20)
f.savefig(f"{OUT}/fig6_zeroshot.png",bbox_inches="tight"); plt.close(f)

# Fig 7: few-shot curves
shots=[1,5,10]
f,ax=plt.subplots(figsize=(6,4))
ax.plot(shots,[.6584,.6676,.6796],"k-o",label="AnomalyGFM",mfc="white",ms=8)
ax.plot(shots,[.5046 if False else .4464,.5046,.5301],"k--s",label="GraphPrompt",mfc="white",ms=8)
ax.plot(shots,[.4272,.4303,.4355],"k:^",label="ARC",mfc="white",ms=8)
ax.set_xticks(shots); ax.set_xlabel("Labeled normal nodes per target graph (shots)"); ax.set_ylabel("Average AUROC"); ax.set_ylim(0.35,0.80)
ax.legend(frameon=False,loc="upper center",ncol=3,fontsize=9.5)
f.savefig(f"{OUT}/fig7_fewshot.png",bbox_inches="tight"); plt.close(f)

# Fig 8: AnomalyGFM ablation
f,ax=plt.subplots(figsize=(7,3.6))
v=["BCE-R","BCE","Feature\nalignment","Full\nAnomalyGFM"]; au=[.5095,.5223,.5901,.6555]; ap=[.0868,.1079,.1100,.2352]
x=np.arange(4); ax.bar(x-0.2,au,0.38,fc=G1,ec=K,hatch="///",label="AUROC"); ax.bar(x+0.2,ap,0.38,fc="#444",ec=K,label="AUPRC")
for i in range(4): ax.text(x[i]-0.2,au[i]+0.01,f"{au[i]:.2f}",ha="center",fontsize=8.5); ax.text(x[i]+0.2,ap[i]+0.01,f"{ap[i]:.2f}",ha="center",fontsize=8.5)
ax.set_xticks(x); ax.set_xticklabels(v); ax.set_ylim(0,0.75); ax.set_ylabel("Average score"); ax.legend(frameon=False,ncol=2,loc="upper left")
f.savefig(f"{OUT}/fig8_anomalygfm_ablation.png",bbox_inches="tight"); plt.close(f)

# Fig 9: inference runtime
f,ax=plt.subplots(figsize=(7,3.4))
m=["AnomalyGFM","UNPrompt","GAT","BWGNN","AnomalyDAE","TAM"]; t=[11.00,19.47,91.88,98.33,170.46,252.52]
ax.barh(m[::-1],t[::-1],fc=G1,ec=K,hatch="..")
for i,val in enumerate(t[::-1]): ax.text(val+4,i,f"{val:.1f}s",va="center",fontsize=9)
ax.set_xlabel("Inference time on YelpChi-all (s)"); ax.set_xlim(0,290)
f.savefig(f"{OUT}/fig9_runtime.png",bbox_inches="tight"); plt.close(f)

# Fig 10: feature standardization concept
f,ax=blank(11,3.4)
for j,(nm,d) in enumerate([("Citation graph","d = 500"),("Review graph","d = 32"),("Transaction graph","d = 166")]):
    box(ax,0.1,2.35-j*1.05,2.3,0.8,f"{nm}\n{d}",fs=9)
    arr(ax,2.4,2.75-j*1.05,3.2,1.65)
box(ax,3.2,1.2,2.5,0.9,"Project to fixed d'\n(PCA / SVD)",fs=9.5)
box(ax,6.2,1.2,2.5,0.9,"Normalize per\ncoordinate / by smoothness",fs=9)
box(ax,9.2,1.2,1.7,0.9,"Shared\nfeature space",fs=9.5,bold=True)
arr(ax,5.7,1.65,6.2,1.65); arr(ax,8.7,1.65,9.2,1.65)
ax.text(7.0,0.5,"Alternative pivot: encode node text with a language model (GRACE, Wild-GAD)",fontsize=8.5,style="italic",ha="center")
f.savefig(f"{OUT}/fig10_feature_alignment.png",bbox_inches="tight"); plt.close(f)
print("ok")
