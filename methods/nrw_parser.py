import pathlib,zipfile,xml.etree.ElementTree as E,re,csv,math,collections
root=pathlib.Path(__file__).resolve().parents[1]
p=root/'data/original/nrw-deposition'
ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
def read(y):
 with zipfile.ZipFile(p/f'OpenStaubLUQS_staubniederschlag_{y}.xlsx') as z:
  ss=[''.join(t.itertext()) for t in E.fromstring(z.read('xl/sharedStrings.xml'))] if 'xl/sharedStrings.xml' in z.namelist() else []
  out={}
  for name in [n for n in z.namelist() if n.startswith('xl/worksheets/sheet') and n.endswith('.xml')]:
   rr=[]
   for row in E.fromstring(z.read(name)).findall('s:sheetData/s:row',ns):
    vals={}
    for c in row.findall('s:c',ns):
     v=c.findtext('s:v',default='',namespaces=ns)
     if c.get('t')=='s' and v:v=ss[int(v)]
     if c.get('t')=='inlineStr':v=''.join(c.find('s:is',ns).itertext())
     if v:vals[re.sub(r'\d','',c.get('r'))]=v
    if vals:rr.append((row.get('r'),vals))
   out[name]=rr
  return out
def num(x):
 try:return float(x)
 except:return None
def points(rows):
 return [(i,r) for i,r in rows if re.fullmatch(r'[A-ZÄÖÜ]{2,6}\s+\d{1,4}[A-Z]?',r.get('A','').strip())]
