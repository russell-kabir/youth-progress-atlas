import csv, json, os, sys, urllib.parse
import sys
R=(sys.argv[1] if len(sys.argv)>1 else 'owid-datasets')+'/datasets'
OUT=sys.argv[2] if len(sys.argv)>2 else 'docs'
KEEP={'World','Japan','United States','United Kingdom','South Korea','China','India','Indonesia','Germany','France','Sweden','Brazil','Nigeria','Australia','Canada','Italy','Netherlands','Western Europe','Africa','Asia','Europe','Latin America','East Asia','Sub-Saharan Africa','Northern America','Oceania','Western Offshoots','Latin America and Caribbean','South and South East Asia','Middle East and North Africa','Eastern Europe'}
def load(d):
    p=f'{R}/{d}/{d}.csv'
    with open(p,encoding='utf-8') as f: return list(csv.DictReader(f))
def num(v):
    v=v.strip().replace('>','').replace('+','').replace(',','')
    return float(v)
def ser(d,col,keep=KEEP,scale=1,allents=False):
    rows=load(d); out={}
    col=[c for c in rows[0].keys() if c.strip()==col.strip()][0]
    for r in rows:
        e=r['Entity']; v=r[col]
        if v in ('',None,'NA','NaN'): continue
        if not allents and e not in keep: continue
        try: x=num(v)
        except ValueError: continue
        out.setdefault(e,[]).append([int(r['Year']),round(x*scale,3)])
    for e in out: out[e].sort()
    return out
GH='https://github.com/owid/owid-datasets/tree/master/datasets/'
def S(id,books,ch,title,unit,d,col,src,defaults,kind='line',note='',claim='',**kw):
    data=ser(d,col,**kw)
    return dict(id=id,books=books,ch=ch,title=title,unit=unit,source=src,repo=GH+urllib.parse.quote(d),kind=kind,note=note,claim=claim,defaults=[x for x in defaults if x in data],data=data)
out=[]
out.append(S('violent-nonstate','BA','Ch. 2 — The Pacification Process','Violent deaths in non-state societies','% of deaths',
 'Ethnographic and Archaeological Evidence on Violent Deaths','Share of violent deaths (non-state societies)','Keeley (1997); Bowles (2009); Pinker (2011), compiled by OWID',[],kind='bar',allents=True,
 claim='Non-state societies show far higher shares of deaths from violence than state societies.',note='Single estimates per society, not time series; OWID stamps them with a placeholder year. Contested — see Holden Karnofsky (Cold Takes) and Ferguson for critiques of site selection.'))
out.append(S('violent-prehist','BA','Ch. 2 — The Pacification Process','Violent deaths at prehistoric archaeological sites','% of deaths',
 'Ethnographic and Archaeological Evidence on Violent Deaths','Share of violent deaths (prehistoric archeological sites)','Bowles (2009) and others via Pinker (2011)',[],kind='bar',allents=True,
 claim='Skeletal evidence suggests high rates of lethal violence before states.',note='Site-level estimates; a common critique is that excavated sites over-represent massacres.'))
out.append(S('homicide-europe','BA EN','Ch. 3 — The Civilizing Process (EN Ch. 12 Safety)','Homicide rates in Western Europe since 1300','per 100,000',
 'Homicide rates in Europe over long-term (Eisner & IHME)','Homicide rate in Europe over long-term (per 100,000)','Eisner (2003, 2014) with IHME for recent years',['England','Italy','Netherlands and Belgium','Scandinavia','Germany and Switzerland'],allents=True,
 claim='Homicide in Western Europe fell roughly 10–50-fold from the late Middle Ages to the 20th century.',note='Early points are 25–50-year averages from court and coroner records.'))
out.append(S('conflict-deaths','BA EN','BA Ch. 5–6 — Long Peace & New Peace; EN Ch. 11 Peace','Deaths in state-based conflicts per 100,000','per 100,000',
 'State-based conflict deaths since 1946, by region and conflict type (PRIO; UCDP 2022)','Deaths in all state-based conflict types per 100,000','PRIO Battle Deaths (1946–) + UCDP (1989–)',['World'],
 claim='Battle deaths from interstate war fell sharply after the mid-20th century.',note='Since 2022 (Ukraine, Gaza, Ethiopia) totals have risen again — update via OWID.'))
out.append(S('executions','BA','Ch. 4 — The Humanitarian Revolution','Reported executions by country','executions',
 'Executions by country - Amnesty International','Number of executions (Amnesty International)','Amnesty International annual reports',['United States','Japan','China'],allents=True,
 claim='Abolition of capital punishment spread through the 20th century.',note='Counts are minimums; China\'s figures are state secrets and reported only as floors. Japan retains the death penalty.'))
out.append(S('rights','BA EN','BA Ch. 7 — Rights Revolutions; EN Ch. 15 Equal Rights','Human rights protection score','latent score (higher = more protection)',
 'Human rights protection – Fariss et al. (2020)','Human rights protection','Fariss et al. (2020), latent variable model',['World','Japan','United States','South Korea','China'],allents=True,
 claim='Respect for physical-integrity rights has risen once changing standards of accountability are modeled.'))
out.append(S('homosexuality','BA EN','BA Ch. 7 — Gay rights; EN Ch. 15','“Homosexuality is never justified”','% of respondents',
 'Homosexuality opinions – WVS (1981-2016)','Percentage reporting homosexuality is never justified','World Values Survey waves 1–6',['Japan','United States','South Korea','Sweden','Germany'],allents=True,
 claim='Tolerance rose across cohorts and countries.'))
out.append(S('school-victim','BA EN','BA Ch. 7 — Children; EN Ch. 12','Violent victimization at US schools','per 1,000 students aged 12+',
 'Violent Victimization - US Bureau of Justice Statistics (2017)','US Violent victimization at school (rates per 1000 people 12+) (US Bureau of Justice Statistics (2017))','US BJS / NCES Indicators of School Crime and Safety',['United States'],
 claim='Children became safer at school from the 1990s on — a useful counterpoint for the Anxious Generation\'s overprotection argument.'))
out.append(S('nukes','EN','Ch. 19 — Existential Threats','Countries possessing nuclear weapons','countries',
 'Nuclear weapons proliferation total – OWID based on Bleek (2017), Nuclear Threat Initiative (2022)','number_nuclweap_possession','Bleek (2017); NTI (2022)',['World']))
out.append(S('lifeexp','EN','Ch. 5 — Life','Life expectancy at birth','years',
 'Life expectancy - Riley (2005), Clio Infra (2015), and UN (2019)','Life expectancy','Riley (2005); Clio Infra; UN WPP (2019)',['World','Japan','United States','India','Nigeria'],
 claim='Global life expectancy more than doubled since the 19th century.'))
out.append(S('childmort','EN','Ch. 5–6 — Life, Health','Share of children dying before age 5 (World)','%',
 'Global child mortality (since 1800) - based on Gapminder and World Bank (2019)','Share dying in first 5 years (based on Gapminder and World Bank (2019))','Gapminder; World Bank (2019)',['World']))
out.append(S('poverty','EN','Ch. 8 — Wealth','Extreme poverty since 1820 ($1.90/day)','% below line',
 'Global extreme poverty! Present and past since 1820 (Moatsos in OECD, 2021)','$1.90 - share of population below poverty line','Moatsos (2021), OECD How Was Life? Vol. II',['World','East Asia','South and South-East Asia','Sub-Saharan Africa','Western Europe'],allents=True,
 claim='The share of humanity in extreme poverty fell from a large majority to under a tenth.',note='EN used Bourguignon & Morrisson + World Bank; this is the newer Moatsos series, which OWID now uses. The $1.90 line has since been revised to $2.15 and then $3.00 (2021 PPP).'))
out.append(S('literacy','EN','Ch. 16 — Knowledge','Literate share of world population','%',
 'Global literacy since 1800 (OWID based on OECD & UNESCO (2019))','Literate world population (OWID based on OECD & UNESCO (2019))','van Zanden et al. (OECD 2014); UNESCO (2019)',['World']))
out.append(S('schooling','EN','Ch. 16 — Knowledge','Average years of schooling, adults','years',
 'Years of Schooling - based on Lee-Lee (2016), Barro-Lee (2018) and UNDP (2018)','Average Total Years of Schooling for Adult Population (Lee-Lee (2016), Barro-Lee (2018) and UNDP (2018))','Lee & Lee (2016); Barro & Lee (2018); UNDP',['World','Japan','United States','India','South Korea'],allents=True))
out.append(S('workhours','EN','Ch. 17 — Quality of Life','Weekly hours, full-time production workers','hours/week',
 'Working Hours Data - Huberman & Minns (2007)','Full-time production workers (male and female) in non-agricultural activities (Weekly Work Hours) (Huberman & Minns (2007))','Huberman & Minns (2007)',['United States','United Kingdom','Germany','France','Australia','Netherlands'],allents=True,
 claim='Western workers gained about 20 hours a week of leisure since 1870.'))
out.append(S('disasters','EN','Ch. 12 — Safety','Global death rate from natural disasters','per 100,000 (decadal)',
 'Global death rates from disasters (EMDAT; UN & HYDE)','Global death rates from natural disasters','EM-DAT; UN & HYDE population',['All natural disasters'],allents=True))
out.append(S('aviation','EN','Ch. 12 — Safety','Fatalities on commercial airliners','deaths',
 'Fatal aviation accidents & fatalties - Aviation Safety Network (ASN)','Fatalities from commercial airliners (ASN)','Aviation Safety Network',['World'],allents=True,
 note='Counts, not rates; departures grew roughly fourfold over the period, so per-flight risk fell far faster.'))
out.append(S('iq','EN','Ch. 16 — Knowledge (Flynn effect)','Average IQ change by region (Flynn effect)','IQ points vs. baseline',
 'IQ Data - Pietschnig and Voracek (2015)','Fullscale IQ change by region 1909-2013 (Pietschnig and Voracek (2015))','Pietschnig & Voracek (2015) meta-analysis',['Global','Asia','Europe','America','Africa'],allents=True,
 note='Several countries show a reversal (“negative Flynn effect”) after ~1990 — relevant to the Anxious Generation\'s cognition chapter.'))
out.append(S('childlabor','EN BA','EN Ch. 17; BA Ch. 7 — Children','Child labor (% of children recorded as working)','%',
 'Incidence of child labor (England, Italy, US, World) - Cunningham and Viazzo (1996) and others','Child Labor (% children recorded as working) (Cunningham and Viazzo (1996) and others)','Cunningham & Viazzo (1996); Basu (1999); ILO',['England','Italy','United States','World, ILO-IPEC'],allents=True))
out.append(S('happiness','EN AG','EN Ch. 18 — Happiness; AG context','Life satisfaction (Cantril ladder, 0–10)','score',
 'World Happiness Report (2022)','Life satisfaction in Cantril Ladder (World Happiness Report 2022)','Gallup World Poll via World Happiness Report 2022',['Japan','United States','South Korea','Sweden','Indonesia'],allents=True,
 note='All ages. WHR 2024 split by age shows the under-30s falling in North America and Western Europe since ~2010 — the Anxious Generation link.'))
out.append(S('suicide-asr','AG EN','AG Ch. 1; EN Ch. 18','Suicide rate, age-standardized','per 100,000',
 'Suicide rates by sex and age (IHME, 2019)','Female suicide rate (age-standardized)','IHME Global Burden of Disease (2019)',['Japan','United States','South Korea','United Kingdom','Sweden'],allents=True,
 note='Female, age-standardized. The age-band columns in this OWID GitHub file are scrambled (e.g., Japan 15–19 jumps 5→27→6 between survey years), so they are excluded here; use current OWID/GBD or national vital statistics for youth rates.'))
out.append(S('suicide-asr-m','AG EN','AG Ch. 1; EN Ch. 18','Suicide rate, age-standardized (male)','per 100,000',
 'Suicide rates by sex and age (IHME, 2019)','Male suicide rate (age-standardized)','IHME Global Burden of Disease (2019)',['Japan','United States','South Korea','United Kingdom','Sweden'],allents=True))
out.append(S('violence-mort','BA EN','EN Ch. 12 Safety','Death rate from all forms of violence, age-standardized','per 100,000',
 'Mortality from all forms of violence  (IHME (2016))','Age-standardized death rate from all forms of violence (IHME (2016))','IHME GBD (2016)',['World','Japan','United States','Brazil','South Korea'],allents=True))
for s in out:
    n=sum(len(v) for v in s['data'].values())
    print(s['id'],len(s['data']),'entities',n,'pts',s['defaults'])
json.dump(out,open(OUT+'/series.json','w'),separators=(',',':'))
with open(OUT+'/series_long.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['series_id','books','chapter','title','unit','entity','year','value','source','repo'])
    for s_ in out:
        for e,pts in s_['data'].items():
            for y,v in pts: w.writerow([s_['id'],s_['books'],s_['ch'],s_['title'],s_['unit'],e,y,v,s_['source'],s_['repo']])
print('wrote',OUT)
