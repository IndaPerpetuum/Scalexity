import matplotlib
matplotlib.use('Agg')
import csv, numpy as np, matplotlib.pyplot as plt
from pathlib import Path
from matplotlib.lines import Line2D
plt.rcParams.update({'font.family':'DejaVu Sans','svg.fonttype':'none','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#9eacb4','xtick.color':'#3e5a69','ytick.color':'#3e5a69','text.color':'#152e46','axes.labelcolor':'#243f56','axes.axisbelow':True})
root = Path(__file__).resolve().parents[1]
output = root / 'build'
output.mkdir(exist_ok=True)
with (root / 'data' / 'Scalexity_Combined_323_09.csv').open(encoding='utf-8-sig') as source:
    rows = list(csv.DictReader(source))
assert len(rows)==len(set(r['id'] for r in rows))==323
check=[r for r in rows if r['era']=='Multicellular' and r['younger_Ma'] and float(r['younger_Ma'])>=1000]
assert [r['id'] for r in check]==['R007','R011','R023']
eras=['Molecular','Cellular','Multicellular']
A=np.array([13.8,1.9,.563])
def fit(t):
 m=np.array([np.median([float(r['length_m']) for r in t if r['era']==e]) for e in eras])
 x=np.log10(A);y=np.log10(m); b,c=np.polyfit(x,y,1)
 rs=1-np.sum((y-c-b*x)**2)/np.sum((y-y.mean())**2)
 return m,b,c,rs
navy='#102e4c';teal='#007c79';red='#b23845';grey='#758698'
fig,(ax,ax2)=plt.subplots(1,2,figsize=(11.4,4.95),gridspec_kw={'width_ratios':[1.25,1]})
fig.subplots_adjust(left=.085,right=.983,top=.88,bottom=.32,wspace=.31)
def label(a,x,y,txt,offset,color=navy):
 a.annotate(txt,(x,y),xytext=offset,textcoords='offset points',color=color,fontsize=9.6,fontweight='bold',bbox=dict(facecolor='white',alpha=.86,edgecolor='none',pad=.3))
for a in (ax,ax2):
 a.set_xscale('log');a.set_yscale('log');a.minorticks_off();a.grid(True,color='#e0e8eb',lw=.8);a.set_xlabel('Lookback age  ·  Gyr  ·  log₁₀  ·  older to younger →',labelpad=7)
ax.set_xlim(17,.43);ax.set_ylim(2e-11,4e1);ax.set_xticks([13.8,7,3.5,1.9,1.047,.563],['13.8','7','3.5','1.9','1.047','0.563']);ax.set_ylabel('Length  ·  m  ·  log₁₀')
ax.set_yticks(10.**np.arange(-10,1,2));ax2.set_xlim(1.79,.925);ax2.set_ylim(.056,1100);ax2.set_yticks([.1,1,10,100,1000],['0.1','1','10','100','1,000']);ax2.set_xticks([1.635,1.4,1.2,1.047],['1.635','1.4','1.2','1.047']);ax2.set_ylabel('Length  ·  mm  ·  log₁₀')
ax.set_title('A    Three era medians at fixed ages',loc='left',fontweight='bold',pad=10)
ax2.set_title('B    Fossils older than one billion years',loc='left',fontweight='bold',pad=10)
out=[]
for j,(name,group,color,style) in enumerate([('Revision 09   /   323 rows',rows,grey,'--'),('Excluding three   /   320 rows',[r for r in rows if r not in check],teal,'-')]):
 m,b,c,rs=fit(group); xx=np.geomspace(.563,13.8,200)
 for a,f in [(ax,1),(ax2,1000)]:a.plot(xx,10**c*xx**b*f,color=color,ls=style,lw=2.2)
 ax.scatter(A,m,facecolor='white',edgecolor=color,marker=['s','o'][j],s=[65,35][j],lw=1.9,zorder=6)
 y=.153-.071*j;fig.add_artist(Line2D([.03,.076],[y,y],transform=fig.transFigure,lw=2.6,color=color,ls=style))
 fig.text(.087,y,name,color=color,va='center',weight='bold');fig.text(.37,y,f'log₁₀(L/m) = −{abs(c):.4f} − {abs(b):.4f} log₁₀(A/Gyr)',va='center');fig.text(.773,y,f'log R² = {rs:.4f}     n = 3',va='center')
 for r in check:
  age=float(r['older_Ma'])/1000;v=float(r['length_m'])*1e3;est=1e3*10**c*age**b
  out.append([name,*m,b,c,rs,r['id'],r['entity'],age,v,est,v/est])
for k,off,x,v in zip(eras,[(5,7),(-42,10),(-95,3)],A,m):label(ax,x,v,k,off)
for i,row in enumerate(out[-3:]):
 x,v,est=row[-4:-1]
 for a,f in [(ax,.001),(ax2,1)]:a.scatter([x],[v*f],marker='D',s=32,color=red,zorder=5,edgecolor='white',lw=.65)
 ax2.vlines(x,est,v,lw=1,color=red,ls=':')
 label(ax2,x,v,['Qingshania','Gaoyuzhuang','Bangiomorpha'][i],[(6,3),(7,-4),(-80,10)][i],red)
ax2.hlines(2,1.030,1.060,color=red)
with open(output / 'Fossil_check.csv','w',newline='',encoding='utf-8') as f:
 w=csv.writer(f);w.writerow(['sample',*eras,'slope','intercept','log_R2','id','evidence','age_Gyr','reported_mm','fit_mm','reported_over_fit']);w.writerows(out)
for ext in ['png','svg']:fig.savefig(output / ('Scalexity_Fossil_Check_01.'+ext),dpi=205,bbox_inches='tight',pad_inches=.09)
plt.close(fig)

