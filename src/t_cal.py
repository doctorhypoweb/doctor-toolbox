def conv(id,t,d,units):
    tool(id,'cal',t,d,[N('x','القيمة'),S('a','من',[(u[0],str(i)) for i,u in enumerate(units)]),S('b','إلى',[(u[0],str(i)) for i,u in enumerate(units)],'1')],
     "if(need(v.x))return MISSING;const U="+json.dumps([u[1] for u in units])+";const base=v.x*U[+v.a];const out=U.map((f,i)=>[%s,fmt(base/f,6)]);return '<div class=\"big\">'+fmt(base/U[+v.b],6)+'</div><br>'+rows(out);" % json.dumps([u[0] for u in units],ensure_ascii=False).replace('[','[',1) .replace('"]','"][i]',1) if False else
     "if(need(v.x))return MISSING;const U="+json.dumps([u[1] for u in units])+",L="+json.dumps([u[0] for u in units],ensure_ascii=False)+";const base=v.x*U[+v.a];return '<div class=\"big\">'+fmt(base/U[+v.b],6)+' '+L[+v.b]+'</div><br>'+rows(U.map((f,i)=>[L[i],fmt(base/f,6)]));",live=True)
conv('c_len','محول الطول','متر وكم وميل وقدم وبوصة',[('متر',1),('كيلومتر',1000),('سم',0.01),('ميل',1609.344),('ياردة',0.9144),('قدم',0.3048),('بوصة',0.0254)])
conv('c_wt','محول الوزن','كجم وجرام ورطل وأونصة',[('كجم',1),('جرام',0.001),('مجم',1e-6),('رطل',0.45359237),('أونصة',0.028349523),('طن',1000),('ستون',6.35029318)])
conv('c_vol','محول الحجم','لتر ومل وجالون وكوب',[('لتر',1),('مل',0.001),('جالون أمريكي',3.785411784),('كوب أمريكي',0.2365882365),('ملعقة كبيرة',0.0147867648),('ملعقة صغيرة',0.00492892159),('أونصة سائلة',0.0295735296)])
conv('c_area','محول المساحة','متر مربع وفدان وهكتار',[('م²',1),('كم²',1e6),('هكتار',1e4),('فدان',4200.833),('قيراط',175.035),('سهم',7.293),('قدم²',0.09290304)])
conv('c_data','محول وحدات البيانات','بايت وكيلوبايت وجيجابايت',[('بايت',1),('KB',1024),('MB',1048576),('GB',1073741824),('TB',1099511627776),('بت',0.125)])
conv('c_speed','محول السرعة','كم/س وميل/س وعقدة',[('كم/ساعة',1),('ميل/ساعة',1.609344),('م/ث',3.6),('عقدة',1.852)])
tool('percent','cal','حاسبة النسبة المئوية','ثلاث حالات شائعة',[N('a','الرقم الأول'),N('b','الرقم الثاني')],r'''
if(need(v.a,v.b))return MISSING;return rows([['كم يساوي '+v.a+'% من '+v.b,fmt(v.a/100*v.b,4)],[v.a+' من '+v.b+' كنسبة',fmt(v.a/v.b*100,2)+'%'],['التغير من '+v.a+' إلى '+v.b,fmt((v.b-v.a)/v.a*100,2)+'%']]);''',live=True)
tool('discount','cal','حاسبة الخصم والضريبة','السعر بعد الخصم وإضافة ضريبة',[N('p','السعر'),N('d','الخصم %',0),N('t','الضريبة %',0)],r'''
if(need(v.p))return MISSING;const a=v.p*(1-(v.d||0)/100),f=a*(1+(v.t||0)/100);return rows([['بعد الخصم',fmt(a,2)],['الضريبة',fmt(f-a,2)],['الإجمالي',fmt(f,2)],['وفرت',fmt(v.p-a,2)]]);''',live=True)
tool('loan','cal','حاسبة القرض والقسط','القسط الشهري وإجمالي الفوائد',[N('p','المبلغ'),N('r','الفائدة السنوية %'),N('y','المدة بالسنوات')],r'''
if(need(v.p,v.r,v.y))return MISSING;const i=v.r/1200,n=v.y*12;const m=i===0?v.p/n:v.p*i/(1-Math.pow(1+i,-n));return rows([['القسط الشهري',fmt(m,2)],['إجمالي المدفوع',fmt(m*n,2)],['إجمالي الفوائد',fmt(m*n-v.p,2)]]);''')
tool('compound','cal','الفائدة المركبة والاستثمار','نمو المبلغ مع إضافات شهرية',[N('p','المبلغ الحالي'),N('m','إضافة شهرية',0),N('r','العائد السنوي %'),N('y','السنوات')],r'''
if(need(v.p,v.r,v.y))return MISSING;let b=v.p;const i=v.r/1200;for(let k=0;k<v.y*12;k++)b=b*(1+i)+(v.m||0);const dep=v.p+(v.m||0)*v.y*12;return rows([['الرصيد النهائي',fmt(b,0)],['إجمالي ما دفعت',fmt(dep,0)],['الأرباح',fmt(b-dep,0)]]);''')
tool('split','cal','تقسيم الفاتورة','حصة كل فرد مع البقشيش',[N('t','الإجمالي'),N('n','عدد الأشخاص',2),N('tip','البقشيش %',0)],r'''
if(need(v.t,v.n))return MISSING;const f=v.t*(1+(v.tip||0)/100);return rows([['الإجمالي',fmt(f,2)],['حصة الفرد',fmt(f/v.n,2)]]);''',live=True)
tool('rate','cal','محول العملات اليدوي','أدخل سعر الصرف بنفسك ليعمل بدون إنترنت',[N('x','المبلغ'),N('r','سعر الصرف (1 وحدة = كم؟)')],r'''
if(need(v.x,v.r))return MISSING;return '<div class="big">'+fmt(v.x*v.r,2)+'</div>';''',live=True)
tool('roman','cal','الأرقام الرومانية','تحويل من وإلى الرومانية',[I('x','رقم أو رقم روماني')],r'''
const x=v.x.trim().toUpperCase();if(/^\d+$/.test(x)){let n=+x;if(n<1||n>3999)return 'من 1 إلى 3999';const m=[[1000,'M'],[900,'CM'],[500,'D'],[400,'CD'],[100,'C'],[90,'XC'],[50,'L'],[40,'XL'],[10,'X'],[9,'IX'],[5,'V'],[4,'IV'],[1,'I']];let o='';for(const [a,b] of m)while(n>=a){o+=b;n-=a}return '<div class="big">'+o+'</div>'}
const mp={I:1,V:5,X:10,L:50,C:100,D:500,M:1000};let t=0;for(let i=0;i<x.length;i++){const a=mp[x[i]],b=mp[x[i+1]];if(!a)return bad('غير صالح');t+=b>a?-a:a}return '<div class="big">'+t+'</div>';''',live=True)
tool('base','dev','محول الأنظمة العددية','عشري وثنائي وسداسي عشري',[I('x','الرقم'),S('f','النظام',[('عشري','10'),('ثنائي','2'),('ثماني','8'),('سداسي عشر','16')])],r'''
const n=parseInt(v.x,+v.f);if(Number.isNaN(n))return bad('غير صالح');return rows([['عشري',n.toString(10)],['ثنائي',n.toString(2)],['ثماني',n.toString(8)],['سداسي عشر',n.toString(16).toUpperCase()]]);''',live=True)
tool('avg','cal','حاسبة المعدل والدرجات','متوسط وإجمالي من قائمة',[T('x','الأرقام')],r'''
const a=v.x.split(/[\s,،]+/).map(Number).filter(x=>!Number.isNaN(x));if(!a.length)return MISSING;const s=a.reduce((x,y)=>x+y,0);return rows([['المجموع',fmt(s,3)],['المتوسط',fmt(s/a.length,3)],['الأكبر',Math.max(...a)],['الأصغر',Math.min(...a)]]);''',live=True)
