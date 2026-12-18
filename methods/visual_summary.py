from pathlib import Path
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib.ticker import MultipleLocator
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'figures'; OUT.mkdir(exist_ok=True)
D=ROOT/'data/derived/nrw-deposition'
with (D/'Auswertung_2019_2024.csv').open() as f: coverage=list(csv.DictReader(f))
with (D/'NRW_Deposition_Standortpanel_Delta_20261211_140801Z.csv').open() as f: delta=list(csv.DictReader(f))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':13,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#253445','xtick.color':'#34465a','ytick.color':'#34465a','text.color':'#182b3b','figure.facecolor':'white','axes.facecolor':'white','savefig.facecolor':'white','figure.dpi':160})
NAVY='#173a56'; RED='#b52d36'; TEAL='#007d76'; GREY='#dfe6eb'; DARK='#182b3b'
def de(x,d=0): return f'{x:.{d}f}'.replace('.',',')
def save(fig,name): fig.savefig(OUT/name,dpi=160,bbox_inches='tight',pad_inches=.25); plt.close(fig)
def head(fig,title,sub): fig.text(.06,.965,title,fontsize=23,fontweight='bold',va='top');fig.text(.06,.90,sub,fontsize=13,va='top',color='#435968')
years=[int(r['year']) for r in coverage]
points=[int(r['listed_points']) for r in coverage]
ni=[int(r['Ni_numeric']) for r in coverage]
fig,ax=plt.subplots(figsize=(11,6.6));fig.subplots_adjust(left=.10,right=.95,top=.76,bottom=.24)
head(fig,'37 Messpunkte weniger · 40 Nickelwerte weniger','NRW-Staubdeposition | Jahresdateien 2019–2024')
ax.plot(years,points,marker='o',ms=9,lw=3,color=NAVY,label='Gelistete Messpunkte')
ax.plot(years,ni,marker='s',ms=7,lw=2.5,color=TEAL,label='Numerische Nickelwerte')
ax.fill_between(years,points,[points[0]]*6,color=RED,alpha=.09)
for x,y in zip(years,points): ax.annotate(str(y),(x,y),xytext=(0,12),textcoords='offset points',ha='center',color=NAVY,fontweight='bold')
for x,y in zip(years,ni): ax.annotate(str(y),(x,y),xytext=(0,-22),textcoords='offset points',ha='center',color=TEAL,fontweight='bold')
ax.set_ylim(0,115);ax.set_xticks(years);ax.set_ylabel('Anzahl');ax.grid(axis='y',alpha=.18);ax.set_axisbelow(True)
ax.legend(loc='lower left',frameon=False,ncol=2,fontsize=11)
fig.text(.10,.145,'−38,1 % gelistete Messpunkte       −41,7 % numerische Nickelwerte',fontweight='bold',color=RED,fontsize=16)
fig.text(.10,.068,'Quelle: Auswertung_2019_2024.csv · Nicht die Gesamtzahl aller NRW-Luftmessstationen.\nUrsachen der Veränderung: Stationsentscheidungen und Ersatzmessungen nicht vollständig belegt.',fontsize=10,color='#435968')
save(fig,'01_messabdeckung.png')
fig,(ax,bx)=plt.subplots(1,2,figsize=(11,7),gridspec_kw={'width_ratios':[1.05,1]});fig.subplots_adjust(left=.13,right=.95,top=.76,bottom=.24,wspace=.55)
head(fig,'Nickel steigt um 16,37 % am festen Panel','Vergleich derselben Messorte 2019–2024 · keine Vermischung wechselnder Standorte')
r=next(r for r in delta if r['stoff']=='Ni')
vals=[float(r['mittel2019']),float(r['mittel2024'])]
ax.bar(['2019','2024'],vals,color=[NAVY,RED],width=.58)
for i,v in enumerate(vals):ax.text(i,v+1.6,de(v,2),ha='center',fontweight='bold',fontsize=15)
ax.axhline(15,color=RED,lw=2,ls='--');ax.text(.5,17,'15',color=RED,fontsize=11,ha='center',bbox=dict(facecolor='white',edgecolor='none',pad=1.5))
ax.set_ylim(0,62);ax.set_ylabel('Nickel (µg/m²/Tag)');ax.set_title('43 feste Nickel-Messorte',fontsize=13,fontweight='bold');ax.grid(axis='y',alpha=.18);ax.set_axisbelow(True)
names={'Staub':'Staub','Pb':'Blei','Cd':'Cadmium','As':'Arsen','Ni':'Nickel'}
rows=sorted(delta,key=lambda r:float(r['aenderung_prozent']))
p=[float(r['aenderung_prozent']) for r in rows];y=range(len(rows))
bx.barh(list(y),p,color=[RED if k>0 else TEAL for k in p],height=.62);bx.axvline(0,color='#687987',lw=1);bx.set_yticks(list(y),[names[r['stoff']] for r in rows]);bx.set_xlim(-26,26);bx.set_xlabel('Änderung (%)');bx.set_title('Alle fünf Messgrößen',fontsize=13,fontweight='bold')
for i,k in enumerate(p):
 if k < -10: bx.text(k+2,i,de(k,2)+' %',va='center',ha='left',fontweight='bold',fontsize=10,color='white')
 else: bx.text(k+(1 if k>=0 else -1),i,('+' if k>=0 else '')+de(k,2)+' %',va='center',ha='left' if k>=0 else 'right',fontweight='bold',fontsize=10,color=DARK)
bx.grid(axis='x',alpha=.18);bx.set_axisbelow(True)
fig.text(.10,.145,'Vergleichswert 15 µg/m²/Tag: 31/43 (2024); 32/43 (2019) darüber.',fontsize=14,fontweight='bold')
fig.text(.10,.073,'Quelle: NRW_Deposition_Standortpanel_Delta_20261211_140801Z.csv; SOLL_IST_WIRKUNG.md.\nStaub: 45 Standorte, übrige Stoffe: 43. Keine repräsentative Landesstichprobe; Ursachen offen.',fontsize=10,color='#435968')
save(fig,'02_festes_panel.png')
fig,ax=plt.subplots(figsize=(11,7.8));fig.subplots_adjust(left=.045,right=.955,top=.81,bottom=.12); ax.set(xlim=(0,1),ylim=(0,1));ax.axis('off')
head(fig,'Wo die Ursachen-Wirkungs-Kette unterbrochen ist','Beispiel: Zementindustrie / Geseke–Erwitte · dokumentierter öffentlicher Arbeitsstand')
items=[
('1  Einsatzstoffe / Prozess','Lücke: Stoffmengen und Metallgehalte je Anlage'),
('2  Emission / Rückstände','Lücke: zeitaufgelöste Frachten, Status und Stoffbilanz'),
('3  Transport / Deposition','NRW-Archiv: 0 Messorte im 20-km-Umkreis Geseke (2019–24);\nnächster gelisteter Messort ca. 68 km entfernt'),
('4  Wasser / Nahrung / Exposition','Lücke: gekoppelte lokale Messreihen und Expositionsdaten'),
('5  Biologische Wirkung','Lücke: zeitlich zugeordnete Dosis und valide Endpunkte')]
ys=[.88,.70,.52,.34,.16]
for i,((ttl,desc),yy) in enumerate(zip(items,ys)):
 c='#936012' if i==2 else RED;bg='#fff7e2' if i==2 else '#fff1f0'
 ax.add_patch(FancyBboxPatch((.09,yy-.066),.82,.13,boxstyle='round,pad=0.012,rounding_size=0.012',facecolor=bg,edgecolor=c,lw=1.5))
 ax.text(.115,yy+.023,ttl,fontsize=15,fontweight='bold',va='center',color=DARK)
 ax.text(.115,yy-.029,desc,fontsize=11.5,color=c,va='center')
 if i<len(ys)-1: ax.add_patch(FancyArrowPatch((.50,yy-.08),(.50,ys[i+1]+.08),arrowstyle='-|>',mutation_scale=12,lw=1.5,color='#596f80'))
fig.text(.06,.053,'Rot = fehlender Nachweis für konkrete Zuordnung; Ocker = regionaler Teilbefund, lokale Lücke.\nQuellen: NRW-Jahresdateien, SOLL_IST_WIRKUNG.md, STATE_OF_KNOWING.md (SL-01–07).',fontsize=10,color='#435968')
save(fig,'03_ursache_wirkung_luecken.png')
fig,ax=plt.subplots(figsize=(11,5.7));fig.subplots_adjust(left=.35,right=.92,top=.73,bottom=.25)
head(fig,'Vier von neun Eingängen bestätigt','Anfragen an Organisationen vom 13.12.2026 · Postfach geprüft am 18.12.2026')
labels=['Persönliche Antworten','Automatische Bestätigung','Keine Antwort gefunden'];v=[3,1,5];cols=[TEAL,NAVY,RED]
ax.barh([2,1,0],v,color=cols,height=.58);ax.set_yticks([2,1,0],labels);ax.set_xlim(0,6);ax.set_xticks(range(6));ax.set_xlabel('Organisationen');ax.grid(axis='x',alpha=.17);ax.set_axisbelow(True)
for i,n in zip([2,1,0],v):ax.text(n+.12,i,str(n),va='center',fontsize=18,fontweight='bold')
fig.text(.06,.105,'Keine dokumentierte vollständige fachliche Prüfung der vier PDFs.',fontsize=13,fontweight='bold',color=RED)
fig.text(.06,.050,'Quelle: correspondence/README.md. Fehlende Antwort ≠ nachgewiesene Nichtzustellung.',fontsize=10,color='#435968')
save(fig,'04_korrespondenz.png')
