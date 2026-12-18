"""Generate the figure from curve.csv. Optional dependency: matplotlib."""
import argparse
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'text.color':'#142a3e','axes.labelcolor':'#405368','xtick.color':'#405368','ytick.color':'#405368','axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'svg.hashsalt':'density'})
navy='#18314a'; teal='#007872'; orange='#b54a21'; grid='#dce5eb'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--lang', choices=('cs', 'en'), default='cs')
english = parser.parse_args().lang == 'en'
def label(cs, en):
    return en if english else cs
def fmt(x, j=None):
    value = '%g' % x
    return value if english else value.replace('.', ',')
p,y=np.loadtxt('curve.csv',skiprows=1,usecols=(0,1),delimiter=',').T
a,b=y[0]/2,y[-1];u=0.09006400565751593
upper=2*((1-p)*a+p*b)/(1+p)
lower=upper-4*u*np.minimum(p,1-p)/(1+p)
fig,(ax,z)=plt.subplots(1,2,figsize=(8.45,3.55),gridspec_kw={'width_ratios':[1.32,1]})
fig.subplots_adjust(left=.067,right=.97,bottom=.18,top=.81,wspace=.31)
for panel in (ax,z):
    panel.yaxis.set_major_formatter(FuncFormatter(fmt));panel.xaxis.set_major_formatter(FuncFormatter(fmt))
    panel.tick_params(length=0,pad=5)
    panel.set_xlabel(label('Podíl dvojek  p', 'Fraction of length-two blocks  p'),labelpad=8)
    panel.grid(axis='y',color=grid,linewidth=.7)
    panel.set_axisbelow(True)
    panel.plot(p,y,lw=2.3,color=teal,zorder=3)
ax.set_title(label('Všechna uspořádání', 'All block orders'),fontsize=12,fontweight='bold',loc='left',pad=19)
ax.set(xlim=(0,1),ylim=(1.763,2.045),xticks=[0,.25,.5,.75,1],yticks=[1.78,1.84,1.9,1.96,2.02])
ax.fill_between(p,lower,upper,color='#dfe9f3',alpha=.9)
ax.plot(p,upper,c='#6b86a0',lw=1);ax.plot(p,lower,c='#6b86a0',lw=1)
ax.scatter([.5,.5],[y[500],lower[500]],s=33,c=[teal,navy],zorder=4)
ax.annotate(label('nezávislé losování', 'Independent blocks'),(.22,y[220]),xytext=(.39,1.995),fontsize=8.6,color=teal,arrowprops=dict(arrowstyle='-',color=teal,lw=.8))
ax.annotate('12 12 12 …',(.5,lower[500]),xytext=(.08,1.786),color=navy,fontsize=8.5,arrowprops=dict(arrowstyle='-',color=navy,lw=.7))
z.set_title(label('Detail minima', 'Near the minimum'),fontsize=12,fontweight='bold',loc='left',pad=19)
z.set(xlim=(.74,1.013),ylim=(1.8299,1.8335),xticks=[.75,.8,.85,.9,.95,1],yticks=[1.830,1.831,1.832,1.833])
z.axhline(b,color=orange,lw=1,ls=(0,(4,3)))
z.scatter([.78435340295,1],[b,b],c=orange,s=35,zorder=4)
z.text(.883,1.83218,label('shodný objem', 'Equal density'),ha='center',color=orange,fontsize=8.7)
z.text(.7843534,1.83155,label('0,78435', '0.78435'),ha='right',color=orange,fontsize=8.7)
z.scatter([.890168705],[1.830135789912],c=teal,s=40,zorder=4)
z.annotate(label('p ≈ 0,89017', 'p ≈ 0.89017'),(.890168705,1.830135789912),xytext=(.894,1.83093),ha='center',color=teal,fontsize=8.7,arrowprops=dict(arrowstyle='-',color=teal,lw=.8))
stem = label("curve", "curve-en")
svg = Path(stem + ".svg")
fig.savefig(svg, metadata={"Date":None})
fig.savefig(stem + ".pdf", metadata={"CreationDate":None})
svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines())+"\n")
