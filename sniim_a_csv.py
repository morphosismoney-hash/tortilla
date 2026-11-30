import sys, csv, re
MES={'Ene':1,'Feb':2,'Mar':3,'Abr':4,'May':5,'Jun':6,'Jul':7,'Ago':8,'Sep':9,'Oct':10,'Nov':11,'Dic':12}
out=sys.argv[1]; rows=[]
for f in sys.argv[2:]:
    lines=open(f,encoding='utf-8').read().replace('\r','').split('\n')
    year=int(re.search(r'Año:\s*(\d{4})',lines[1]+lines[0]).group(1))
    canal=None; hdr=None; estado=None
    for ln in lines:
        if 'Tortillerías por ciudad' in ln: canal='Tortillería'; hdr=None; continue
        if 'Autoservicios por ciudad' in ln: canal='Autoservicio'; hdr=None; continue
        c=ln.split('\t')
        if c[0]=='Estado':
            fechas=[]
            for d in c[2:]:
                dd,mm=d.strip().split('-'); fechas.append(f'{year}-{MES[mm]:02d}-{int(dd):02d}')
            hdr=fechas; estado=None; continue
        if canal and hdr and len(c)>2:
            if len(c)==len(hdr)+1:
                est,ciu,vals='Nacional','Nacional (ponderado por población)',c[1:]
            else:
                if c[0].strip(): estado=c[0].strip()
                est,ciu,vals=estado,c[1].strip(),c[2:]
            assert len(vals)==len(hdr), (f,ln[:60])
            for fe,v in zip(hdr,vals):
                v=v.strip()
                rows.append([fe,canal,est,ciu,'' if v in ('','ND') else v])
with open(out,'w',newline='',encoding='utf-8') as g:
    w=csv.writer(g); w.writerow(['fecha','canal','estado','ciudad','precio_mxn_kg']); w.writerows(rows)
print('filas',len(rows))
