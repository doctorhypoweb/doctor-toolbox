import json, os, html
CATS = {
 'med':('🩺','حاسبات طبية وأورام'),
 'txt':('✍️','كتابة المحتوى والنصوص'),
 'soc':('📣','السوشيال ميديا'),
 'web':('🌐','المواقع وووردبريس وSEO'),
 'dev':('💻','أدوات المطورين'),
 'cal':('🧮','حاسبات وتحويلات'),
 'time':('📅','الوقت والتاريخ'),
 'img':('🖼️','الصور والألوان'),
 'sec':('🔐','الأمان والتشفير'),
 'prod':('✅','الإنتاجية والتنظيم'),
}
TOOLS=[]
def N(id,label,default='',ph=''): return dict(id=id,label=label,type='n',default=default,ph=ph)
def I(id,label,default='',ph=''): return dict(id=id,label=label,type='i',default=default,ph=ph)
def T(id,label,default='',ph=''): return dict(id=id,label=label,type='t',default=default,ph=ph)
def S(id,label,opts,default=None): return dict(id=id,label=label,type='s',opts=opts,default=default if default is not None else opts[0][1])
def D(id,label,default=''): return dict(id=id,label=label,type='d',default=default)
def DT(id,label,default=''): return dict(id=id,label=label,type='dt',default=default)
def F(id,label,multiple=False,accept='*/*'): return dict(id=id,label=label,type='f',multiple=multiple,accept=accept)
def C(id,label,default='#0d9488'): return dict(id=id,label=label,type='c',default=default)
def K(id,label,default=False): return dict(id=id,label=label,type='k',default=default)
def R(id,label,default=50,mn=0,mx=100): return dict(id=id,label=label,type='r',default=default,min=mn,max=mx)
def tool(id,cat,t,d,inputs,js,live=False,btn='احسب'):
    TOOLS.append(dict(id=id,cat=cat,t=t,d=d,inputs=inputs,js=js,live=live,btn=btn))
exec(open('t_med.py').read())
exec(open('t_txt.py').read())
exec(open('t_web.py').read())
exec(open('t_cal.py').read())
exec(open('t_misc.py').read())
os.makedirs('site/tools',exist_ok=True)
tpl=open('page.html').read()
ids=set()
import random
for t in TOOLS:
    rel=[x for x in TOOLS if x['cat']==t['cat'] and x['id']!=t['id']]
    random.Random(t['id']).shuffle(rel)
    t['rel']=''.join('<a href="%s.html">%s</a>'%(x['id'],html.escape(x['t'])) for x in rel[:6])
    assert t['id'] not in ids,t['id']; ids.add(t['id'])
    cfg=dict(inputs=t['inputs'],live=t['live'],btn=t['btn'])
    js=t['js']
    body=tpl.replace('%%TITLE%%',html.escape(t['t'])).replace('%%DESC%%',html.escape(t['d'])).replace('%%ICON%%',CATS[t['cat']][0]).replace('%%CATNAME%%',CATS[t['cat']][1]).replace('%%REL%%',t['rel']).replace('%%BTN%%',t['btn']).replace('%%CFG%%',json.dumps(cfg,ensure_ascii=False)).replace('%%RUN%%','async function(v){'+js+'}').replace('%%MED%%','<p class="disc">⚠️ هذه الأداة مساعدة للحساب فقط ولا تغني عن الحكم السريري والمراجعة من المصادر والبروتوكولات المعتمدة. راجع النتائج دائماً قبل أي قرار علاجي.</p>' if t['cat']=='med' else '')
    open(f"site/tools/{t['id']}.html",'w').write(body)
meta=[dict(id=t['id'],cat=t['cat'],t=t['t'],d=t['d']) for t in TOOLS]
idx=open('index.html').read().replace('%%DATA%%',json.dumps(dict(cats=CATS,tools=meta),ensure_ascii=False)).replace('%%COUNT%%',str(len(TOOLS)))
open('site/index.html','w').write(idx)
print(len(TOOLS),'tools')
