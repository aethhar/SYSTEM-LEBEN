"""NRW depositions: reproduce fixed-location panel, 2019–2024. Prints results; does not overwrite originals."""
import pathlib,hashlib,json,statistics,csv,sys
from decimal import Decimal,ROUND_HALF_UP
root=pathlib.Path(__file__).resolve().parents[1]
p=root/'data/original/nrw-deposition'
# Use only the read-only parser definitions, never the older script's write section.
from nrw_parser import read, num, points
manifest={r['year']:r for r in json.loads((p/'Manifest_20261211.json').read_text())}
years=list(range(2019,2025));data={};loc={}
for y in years:
 f=p/f'OpenStaubLUQS_staubniederschlag_{y}.xlsx'
 assert hashlib.sha256(f.read_bytes()).hexdigest()==manifest[y]['sha256']
 d=read(y)
 data[y]={r['A']:(i,r) for i,r in points(d['xl/worksheets/sheet2.xml'])}
 loc[y]={r['A']:(num(r.get('B')),num(r.get('C'))) for i,r in points(d['xl/worksheets/sheet5.xml'])}
common=set.intersection(*(set(data[y]) for y in years))
stable={k for k in common if all(None not in loc[y][k] and loc[y][k]==loc[2019][k] for y in years)}
def over(x,t,n):
 return Decimal(str(x)).quantize(Decimal(1).scaleb(-n),rounding=ROUND_HALF_UP)>Decimal(str(t))
w=csv.writer(sys.stdout)
w.writerow(['stoff','jahr','n','einheit','mittel','median','IW','n_ueber_IW_gerundet','anteil'])
for c,name,t,n,unit in [('B','Staub',.35,2,'g/m2/d'),('C','Pb',100,0,'ug/m2/d'),('D','Cd',2,0,'ug/m2/d'),('E','As',4,0,'ug/m2/d'),('F','Ni',15,0,'ug/m2/d')]:
 cohort=sorted(k for k in stable if all(num(data[y][k][1].get(c)) is not None for y in years))
 for y in years:
  v=[num(data[y][k][1].get(c)) for k in cohort]
  n_over=sum(over(x,t,n) for x in v)
  w.writerow([name,y,len(v),unit,statistics.mean(v),statistics.median(v),t,n_over,n_over/len(v)])
