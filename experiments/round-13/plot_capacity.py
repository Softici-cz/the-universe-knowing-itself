"""Plot the same 32 test cells against two candidate predictors. Run after arrow_capacity.py."""
from io import StringIO
from pathlib import Path
import numpy as np
from scipy.special import ndtri
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from arrow_capacity import D0, HIGH, FAST, law, line


def divergence(v):
    return [2*v*np.arctanh(v), 2*ndtri((1+v)/2)**2, 4*v**2/(1-v**2), HIGH*v]


def main():
    directory=Path(__file__).parent
    data=(directory/'arrow-capacity-output.txt').read_text()
    block=data.split("V, theory, exchange, drift, rotor, ring\n")[1].split("Largest absolute")[0]
    v,theory,*points=np.loadtxt(StringIO(block),delimiter=",").T
    grid=np.linspace(.001,.88,300)
    rule=line(*FAST)
    exact=np.array([law(rule,(1+x)/2)[0][-1] for x in grid])
    np.testing.assert_allclose([law(rule,(1+x)/2)[0][-1] for x in v],theory,atol=6e-7)
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'svg.fonttype':'none',
                         'svg.hashsalt':'note26capacity','path.simplify':False,
                         'axes.spines.top':False, 'axes.spines.right':False,
                         'axes.spines.left':False, 'axes.edgecolor':'#A5B6BF'})
    ink='#142F40'
    colors=['#006889','#DB7028','#6B43A6','#008164']
    fig=plt.figure(figsize=(12,5.9),facecolor='white')
    fig.text(.044,.922,'Can four bits reveal the direction of time?',size=20,color=ink,weight='bold')
    fig.text(.045,.865,'One fixed controller, four physical models. Each point on the left represents 5,000 independent decisions.',
             color='#43586A',size=11)
    left=fig.add_axes([.09,.255,.39,.455])
    right=fig.add_axes([.585,.255,.39,.455])
    for ax,title in [(left,'A    Matched mean evidence can mislead'),(right,'B    A common curve for one sign per record')]:
        ax.set_title(title,loc='left',pad=16,size=11.4,color=ink,weight='bold')
        ax.set_ylim(-.024,1.04)
        ax.set_yticks(np.linspace(0,1,6),[f'{k}%' for k in range(0,101,20)])
        ax.grid(axis='y',color='#DCE4E9',lw=.8)
        ax.set_axisbelow(True)
        ax.tick_params(axis='both',length=0,pad=6,colors='#405669')
        ax.minorticks_off()
    left.set_xscale('log')
    left.minorticks_off()
    left.set_xlim(.004,10)
    left.set_xticks([.005,.02,.1,.5,2,10],['0.005','0.02','0.1','0.5','2','10'])
    left.set_xlabel('Observed KL divergence D (nats, log scale)',color=ink,labelpad=9)
    left.set_ylabel('Correct forward verdict',color=ink,labelpad=8)
    left.axvline(D0,color='#687886',lw=1,ls='--',zorder=1)
    left.text(D0*1.14,.525,'D = 0.549',color='#52667A',size=9)
    for k,(label,marker) in enumerate(zip(['Heat exchange','Drift','Rotor','Two-channel ring'],['o','^','s','D'])):
        left.plot(divergence(grid)[k],exact,color=colors[k],lw=2)
        left.scatter(divergence(v)[k],points[k],s=32,marker=marker,c=colors[k],label=label,
                     edgecolors='white',linewidths=.6,zorder=3)
    left.legend(ncol=2,loc='upper center',bbox_to_anchor=(.50,-.304),frameon=False,
                fontsize=9.6,labelcolor=ink,handletextpad=.3,columnspacing=1.3)
    right.set_xlim(0,.86)
    right.set_xticks(np.arange(0,.81,.2))
    right.set_xlabel('Total variation V between forward and reverse',color=ink,labelpad=9)
    right.plot(grid,exact,color=ink,lw=2.2,label='Exact probability')
    right.scatter(v,np.mean(points,axis=0),marker='o',facecolors='white',edgecolors=ink,
                  s=38,lw=1.4,label='Mean of four simulations',zorder=3)
    right.legend(ncol=1,loc='upper center',bbox_to_anchor=(.50,-.304),frameon=False,
                 fontsize=9.6,labelcolor=ink,handletextpad=.6)
    fig.savefig(directory/'arrow-capacity.svg',metadata={'Date':None,'Creator':'Research Note 26',
                'Title':'A four-bit observer of time reversal',
                'Description':'Four physical models differ when plotted against KL. After observing the sign, the response is a single function of total variation.'})
    plt.close(fig)


if __name__=='__main__':
    main()
