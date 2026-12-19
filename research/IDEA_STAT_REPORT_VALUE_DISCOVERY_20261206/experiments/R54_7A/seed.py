import sqlite3, csv, json, itertools, pathlib, random
from fractions import Fraction as F
P=pathlib.Path(__file__).resolve().parent
NAMES=('A','B','C'); MASKS=range(8)
label=lambda m: ''.join(n for i,n in enumerate(NAMES) if m>>i&1) or '-'
rng=random.Random(4213); theta=[rng.gauss(100,1) for _ in range(2)]
spec=[('a0',0,['D0','A'],'K0'),('e1',0,['D0'],'K0'),('e2',0,['D0'],'C'),('e3',0,['D0'],'C'),('a1',0,['A'],'K0'),('a2',0,['A'],'C'),('a3',0,['A'],'C'),('a4',0,['A'],'C'),('b1',0,['B'],'K0')]+[(f'f{i}',1,['D0'],'K0') for i in range(6)]+[('b2',1,['B'],'K0'),('b3',1,['B'],'K0')]
con=sqlite3.connect(':memory:');con.executescript('CREATE TABLE region(region INTEGER PRIMARY KEY,population_weight REAL); CREATE TABLE shipment(shipment_id TEXT PRIMARY KEY,region INTEGER,units REAL); CREATE TABLE cost_obs(source TEXT,shipment_token TEXT,cost REAL); CREATE TABLE crosswalk(source TEXT,shipment_token TEXT,shipment_id TEXT); CREATE TABLE active_sources(source TEXT PRIMARY KEY);')
con.executemany('INSERT INTO region VALUES (?,?)',[(0,.5),(1,.5)])
own=[set(),set()]; allcost={}
for key,g,srcs,mp in spec:
    v=rng.gauss(theta[g],1); tok='invoice_'+key; allcost[key]=(g,v,srcs,mp)
    con.execute('INSERT INTO shipment VALUES (?,?,1)',(key,g))
    for src in srcs:
        con.execute('INSERT INTO cost_obs VALUES (?,?,?)',(src,tok,v))
        if src in ('A','B'): own['AB'.index(src)].add(key)
    con.execute('INSERT INTO crosswalk VALUES (?,?,?)',(mp,tok,key))
con.execute('INSERT INTO crosswalk VALUES (?,?,?)',('C','invoice_a0','a0'))
con.execute("INSERT INTO crosswalk SELECT 'K1',shipment_token,shipment_id FROM crosswalk WHERE source='C'")

