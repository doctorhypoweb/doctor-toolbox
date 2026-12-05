SEX=S('sex','الجنس',[('ذكر','m'),('أنثى','f')])
tool('bmi','med','مؤشر كتلة الجسم BMI','يحسب BMI ويصنفه حسب منظمة الصحة العالمية',[N('w','الوزن (كجم)'),N('h','الطول (سم)')],r'''
if(need(v.w,v.h))return MISSING;const b=v.w/Math.pow(v.h/100,2);
const c=b<18.5?'نقص وزن':b<25?'وزن طبيعي':b<30?'زيادة وزن':b<35?'سمنة درجة 1':b<40?'سمنة درجة 2':'سمنة درجة 3';
return '<div class="big">'+fmt(b,1)+' كجم/م²</div>'+c;''')
tool('bsa','med','مساحة سطح الجسم BSA','Mosteller وDuBois وHaycock لمساحة سطح الجسم (حساب مساحة فقط، بدون أي جرعة)',[N('w','الوزن (كجم)'),N('h','الطول (سم)')],r'''
if(need(v.w,v.h))return MISSING;
const m=Math.sqrt(v.h*v.w/3600),d=0.007184*Math.pow(v.w,0.425)*Math.pow(v.h,0.725),hc=0.024265*Math.pow(v.w,0.5378)*Math.pow(v.h,0.3964);
return rows([['Mosteller',fmt(m,2)+' م²'],['DuBois',fmt(d,2)+' م²'],['Haycock',fmt(hc,2)+' م²']])+'<br>الأداة تحسب مساحة السطح فقط، ولا تحسب أي جرعة. الجرعة تُؤخذ من البروتوكول المعتمد.';''')
tool('crcl','med','تصفية الكرياتينين Cockcroft-Gault','CrCl بالمل/دقيقة، مع خيار الوزن الفعلي أو المثالي أو المعدل',[N('age','العمر (سنة)'),N('w','الوزن الفعلي (كجم)'),N('h','الطول (سم)'),N('scr','الكرياتينين (mg/dL)'),SEX,S('wt','الوزن المستخدم',[('الفعلي','a'),('المثالي','i'),('المعدل','j')],'j')],r'''
if(need(v.age,v.w,v.h,v.scr)||v.scr<=0)return MISSING;
const inch=v.h/2.54;const ibw=(v.sex==='m'?50:45.5)+2.3*Math.max(0,inch-60);const adj=ibw+0.4*(v.w-ibw);
const W=v.wt==='a'?v.w:v.wt==='i'?ibw:adj;
let c=(140-v.age)*W/(72*v.scr);if(v.sex==='f')c*=0.85;
return '<div class="big">'+fmt(c,1)+' مل/دقيقة</div>'+rows([['الوزن المستخدم',fmt(W,1)+' كجم'],['الوزن المثالي IBW',fmt(ibw,1)+' كجم']])+'<br>هذه تصفية كرياتينين تقديرية بالمل/دقيقة، وليست eGFR مفهرساً لمساحة 1.73 م². لا تُخلط بين الوحدتين.';''')
tool('egfr','med','معدل الترشيح egFR (CKD-EPI 2021)','معادلة CKD-EPI 2021 بدون عامل العرق',[N('age','العمر'),N('scr','الكرياتينين (mg/dL)'),SEX],r'''
if(need(v.age,v.scr)||v.scr<=0)return MISSING;const f=v.sex==='f';const k=f?0.7:0.9,a=f?-0.241:-0.302;
let e=142*Math.pow(Math.min(v.scr/k,1),a)*Math.pow(Math.max(v.scr/k,1),-1.2)*Math.pow(0.9938,v.age)*(f?1.012:1);
const st=e>=90?'G1':e>=60?'G2':e>=45?'G3a':e>=30?'G3b':e>=15?'G4':'G5';
return '<div class="big">'+fmt(e,0)+' مل/دقيقة/1.73م²</div>مرحلة الكلى المزمن: '+st+'<br>القيمة مفهرسة لمساحة سطح 1.73 م² وليست GFR مطلقاً بالمل/دقيقة. للتحويل إلى مل/دقيقة: eGFR × BSA ÷ 1.73. لا تُدخل كما هي في أي حساب جرعة يعتمد على GFR المقاس.';''')
# calvert (جرعة كاربوبلاتين) أُوقف مؤقتاً للمراجعة العلمية — انظر tools/calvert.html
tool('ibw','med','الوزن المثالي والمعدل','IBW وAdjBW حسب Devine',[N('h','الطول (سم)'),N('w','الوزن الفعلي (كجم)'),SEX],r'''
if(need(v.h,v.w))return MISSING;const ibw=(v.sex==='m'?50:45.5)+2.3*Math.max(0,v.h/2.54-60);
return rows([['الوزن المثالي',fmt(ibw,1)+' كجم'],['الوزن المعدل',fmt(ibw+0.4*(v.w-ibw),1)+' كجم'],['نسبة الوزن الفعلي للمثالي',fmt(v.w/ibw*100,0)+'%']]);''')
tool('cacorr','med','الكالسيوم المصحح بالألبومين','Ca المصحح = Ca + 0.8×(4 − الألبومين)',[N('ca','الكالسيوم (mg/dL)'),N('alb','الألبومين (g/dL)')],r'''
if(need(v.ca,v.alb))return MISSING;const c=v.ca+0.8*(4-v.alb);
const s=c>14?'فرط كالسيوم شديد':c>12?'فرط كالسيوم متوسط':c>10.5?'فرط كالسيوم خفيف':c<8.5?'نقص كالسيوم':'ضمن الطبيعي';
return '<div class="big">'+fmt(c,2)+' mg/dL</div>'+s;''')
tool('anc','med','العدد المطلق للعدلات ANC','يحسب ANC ودرجة نقص العدلات حسب CTCAE',[N('wbc','WBC (خلية/ميكرولتر)'),N('n','العدلات %'),N('b','العصويات %',0)],r'''
if(need(v.wbc,v.n))return MISSING;const a=v.wbc*(v.n+(v.b||0))/100;
const g=a<500?'درجة 4':a<1000?'درجة 3':a<1500?'درجة 2':'فوق 1500 (الدرجة 1 تُحدد مقابل الحد الأدنى الطبيعي للمعمل)';
return '<div class="big">'+fmt(a,0)+' /µL</div>'+g+(a<500?'<br><span class="bad">نقص عدلات شديد: انتبه لحمى نقص العدلات</span>':'');''')
tool('qtc','med','QTc المصحح','Bazett وFridericia وFramingham وHodges',[N('qt','QT (مللي ثانية)'),N('hr','معدل القلب (نبضة/دقيقة)')],r'''
if(need(v.qt,v.hr))return MISSING;const rr=60/v.hr;
return rows([['Bazett',fmt(v.qt/Math.sqrt(rr),0)+' ms'],['Fridericia',fmt(v.qt/Math.cbrt(rr),0)+' ms'],['Framingham',fmt(v.qt+154*(1-rr),0)+' ms'],['Hodges',fmt(v.qt+1.75*(v.hr-60),0)+' ms']])+'<br>يفضل Fridericia عند سرعة القلب العالية. القيمة فوق 500 ms خطر.';''')
tool('nacorr','med','الصوديوم المصحح للسكر','Na المصحح = Na + 1.6 × (الجلوكوز − 100)/100',[N('na','الصوديوم (mEq/L)'),N('glu','الجلوكوز (mg/dL)')],r'''
if(need(v.na,v.glu))return MISSING;return rows([['معامل 1.6',fmt(v.na+1.6*(v.glu-100)/100,1)],['معامل 2.4',fmt(v.na+2.4*(v.glu-100)/100,1)]]);''')
tool('aniongap','med','الفجوة الأنيونية Anion Gap','مع التصحيح بالألبومين',[N('na','Na'),N('cl','Cl'),N('hco3','HCO3'),N('alb','الألبومين (g/dL) اختياري')],r'''
if(need(v.na,v.cl,v.hco3))return MISSING;const g=v.na-v.cl-v.hco3;let o=rows([['الفجوة',fmt(g,1)]]);
if(!Number.isNaN(v.alb))o=rows([['الفجوة',fmt(g,1)],['المصححة',fmt(g+2.5*(4-v.alb),1)]]);return o+'الطبيعي تقريباً 8-12.';''')
tool('osm','med','أوسمولارية المصل','2×Na + جلوكوز/18 + BUN/2.8',[N('na','Na'),N('glu','الجلوكوز mg/dL'),N('bun','BUN mg/dL')],r'''
if(need(v.na,v.glu,v.bun))return MISSING;return '<div class="big">'+fmt(2*v.na+v.glu/18+v.bun/2.8,0)+' mOsm/kg</div>';''')
tool('drip','med','معدل التنقيط والمحاليل','مل/ساعة وقطرة/دقيقة',[N('vol','الحجم (مل)'),N('h','المدة (ساعة)'),S('df','معامل القطرة',[('20 قطرة/مل','20'),('15 قطرة/مل','15'),('60 (ميكرو)','60'),('10','10')])],r'''
if(need(v.vol,v.h)||v.h<=0)return MISSING;return rows([['المعدل',fmt(v.vol/v.h,1)+' مل/ساعة'],['القطرات',fmt(v.vol*v.df/(v.h*60),0)+' قطرة/دقيقة']]);''')
tool('maint','med','سوائل الصيانة 4-2-1','احتياج السوائل اليومي والساعي بالوزن',[N('w','الوزن (كجم)')],r'''
if(need(v.w))return MISSING;const w=v.w;const h=w<=10?w*4:w<=20?40+(w-10)*2:60+(w-20);return rows([['الساعي',fmt(h,0)+' مل/ساعة'],['اليومي',fmt(h*24,0)+' مل/يوم']]);''')
tool('dosewt','med','جرعة حسب الوزن','جرعة مجم/كجم وعدد الجرعات والتركيز',[N('w','الوزن (كجم)'),N('mpk','الجرعة (مجم/كجم)'),N('n','عدد الجرعات يومياً',1),N('conc','التركيز (مجم/مل) اختياري')],r'''
if(need(v.w,v.mpk,v.n))return MISSING;const d=v.w*v.mpk;let r=[['الجرعة الواحدة',fmt(d,1)+' مجم'],['اليومية',fmt(d*v.n,1)+' مجم']];if(!Number.isNaN(v.conc)&&v.conc>0)r.push(['الحجم للجرعة',fmt(d/v.conc,2)+' مل']);return rows(r)+'<br>حساب فقط: قيمة مجم/كجم يجب أن تأتي من البروتوكول المعتمد.';''')
tool('dosebsa','med','جرعة حسب BSA وتخفيضها','جرعة مجم/م² مع نسبة تخفيض',[N('bsa','BSA (م²)'),N('d','الجرعة (مجم/م²)'),N('red','نسبة التخفيض %',0),N('cap','حد أقصى للجرعة (اختياري)')],r'''
if(need(v.bsa,v.d))return MISSING;let f=v.bsa*v.d*(1-(v.red||0)/100);let n='';if(!Number.isNaN(v.cap)&&f>v.cap){f=v.cap;n='<br>تم تطبيق الحد الأقصى.'}return '<div class="big">'+fmt(f,1)+' مجم</div>'+n+'<br>حساب فقط: قيمة مجم/م² ونسبة التخفيض والحد الأقصى يجب أن تأتي من البروتوكول المعتمد.';''')
tool('childpugh','med','Child-Pugh','تصنيف وظائف الكبد',[N('bil','البيليروبين (mg/dL)'),N('alb','الألبومين (g/dL)'),N('inr','INR'),S('asc','الاستسقاء',[('لا يوجد','1'),('خفيف','2'),('متوسط-شديد','3')]),S('enc','اعتلال الدماغ',[('لا يوجد','1'),('درجة 1-2','2'),('درجة 3-4','3')])],r'''
if(need(v.bil,v.alb,v.inr))return MISSING;const s=(v.bil<2?1:v.bil<=3?2:3)+(v.alb>3.5?1:v.alb>=2.8?2:3)+(v.inr<1.7?1:v.inr<=2.3?2:3)+(+v.asc)+(+v.enc);
return '<div class="big">'+s+' نقطة: الفئة '+(s<=6?'A':s<=9?'B':'C')+'</div>';''')
tool('meld','med','MELD','درجة MELD الكلاسيكية',[N('bil','البيليروبين'),N('inr','INR'),N('cr','الكرياتينين'),N('na','Na (اختياري لـ MELD-Na)')],r'''
if(need(v.bil,v.inr,v.cr))return MISSING;const b=Math.max(1,v.bil),i=Math.max(1,v.inr),c=Math.min(4,Math.max(1,v.cr));
const m=Math.round(3.78*Math.log(b)+11.2*Math.log(i)+9.57*Math.log(c)+6.43);let o='<div class="big">MELD '+m+'</div>';
if(!Number.isNaN(v.na)){const na=Math.min(137,Math.max(125,v.na));const mn=Math.round(m+1.32*(137-na)-0.033*m*(137-na));o+='MELD-Na: '+mn}return o;''')
tool('tumdt','med','زمن مضاعفة الورم','Td = t·ln2 / ln(V2/V1)، من الأحجام أو الأقطار',[N('d1','القطر الأول (مم)'),N('d2','القطر الثاني (مم)'),N('t','الأيام بين القياسين')],r'''
if(need(v.d1,v.d2,v.t))return MISSING;const v1=Math.PI/6*Math.pow(v.d1,3),v2=Math.PI/6*Math.pow(v.d2,3);
if(v2===v1)return 'لا تغير في الحجم.';const td=v.t*Math.log(2)/Math.log(v2/v1);
return rows([['الحجم الأول',fmt(v1,0)+' مم³'],['الحجم الثاني',fmt(v2,0)+' مم³'],['زمن المضاعفة',td>0?fmt(td,0)+' يوم':'سالب: الورم ينكمش (نصف العمر '+fmt(-td,0)+' يوم)']]);''')
tool('anthra','med','الجرعة التراكمية للأنثراسيكلين','تحويل إلى مكافئ دوكسوروبيسين (معاملات BC Cancer 2025 وeviQ)',[S('dr','الدواء',[('Doxorubicin','1'),('Epirubicin','0.67'),('Daunorubicin','0.5'),('Idarubicin','5'),('Mitoxantrone','10')]),N('dose','الجرعة (مجم/م²)'),N('n','عدد الدورات'),N('prev','جرعة سابقة مكافئة (مجم/م²)',0)],r'''
if(need(v.dose,v.n))return MISSING;const t=v.dose*v.n*(+v.dr)+(v.prev||0);return '<div class="big">'+fmt(t,0)+' مجم/م² مكافئ دوكسوروبيسين</div>المعاملات المستخدمة: دوكسوروبيسين 1، إيبيروبيسين 0.67، داونوروبيسين 0.5، إيداروبيسين 5، ميتوكسانترون 10 (BC Cancer 2025 / eviQ). حدود المراقبة تختلف بين المراجع: 450-550 مجم/م² للدوكسوروبيسين في المراجع الكلاسيكية، و300 مجم/م² كحد مراقبة عند BC Cancer. القرار يعتمد على البروتوكول وعوامل الخطر القلبية.';''')
tool('recist','med','RECIST 1.1 مبسط','تقييم الاستجابة من مجموع أقطار الأورام الهدف (مم)',[N('base','المجموع الأساسي'),N('nadir','أقل مجموع سابق (Nadir)'),N('cur','المجموع الحالي'),K('newl','ظهور آفة جديدة')],r'''
if(need(v.base,v.nadir,v.cur))return MISSING;const fb=(v.cur-v.base)/v.base*100,fn=v.nadir>0?(v.cur-v.nadir)/v.nadir*100:0;
let r;if(v.newl||(fn>=20&&v.cur-v.nadir>=5))r='PD تقدم المرض';else if(v.cur===0)r='CR استجابة كاملة (للآفات الهدف، تحقق من غير الهدف والعقد)';else if(fb<=-30)r='PR استجابة جزئية';else r='SD استقرار';
return '<div class="big">'+r+'</div>'+rows([['التغير عن الأساس',fmt(fb,1)+'%'],['التغير عن Nadir',fmt(fn,1)+'%']])+'مبسط: لا يشمل الآفات غير الهدف ولا العقد.';''')
tool('labconv','med','محول وحدات التحاليل','جلوكوز وكرياتينين ودهون وغيرها بين الوحدات',[S('l','التحليل',[('جلوكوز mg/dL ← mmol/L','0.0555'),('جلوكوز mmol/L ← mg/dL','18.016'),('كرياتينين mg/dL ← µmol/L','88.4'),('كرياتينين µmol/L ← mg/dL','0.01131'),('كوليسترول mg/dL ← mmol/L','0.02586'),('تراي جليسريد mg/dL ← mmol/L','0.01129'),('بيليروبين mg/dL ← µmol/L','17.1'),('كالسيوم mg/dL ← mmol/L','0.2495'),('هيموجلوبين g/dL ← g/L','10'),('BUN mg/dL ← urea mmol/L','0.357'),('ألبومين g/dL ← g/L','10')]),N('x','القيمة')],r'''
if(need(v.x))return MISSING;return '<div class="big">'+fmt(v.x*(+v.l),3)+'</div>';''')
tool('eag','med','HbA1c ومتوسط السكر','eAG = 28.7×A1c − 46.7',[N('a','HbA1c %')],r'''
if(need(v.a))return MISSING;const e=28.7*v.a-46.7;return rows([['mg/dL',fmt(e,0)],['mmol/L',fmt(e/18.016,1)]]);''')
tool('map','med','ضغط الدم المتوسط MAP','MAP وضغط النبض',[N('s','الانقباضي'),N('d','الانبساطي')],r'''
if(need(v.s,v.d))return MISSING;return rows([['MAP',fmt((v.s+2*v.d)/3,0)+' mmHg'],['ضغط النبض',fmt(v.s-v.d,0)+' mmHg']]);''')
tool('packyr','med','Pack-years التدخين','عدد العلب يومياً × سنوات التدخين',[N('p','عدد السجائر يومياً'),N('y','السنوات')],r'''
if(need(v.p,v.y))return MISSING;return '<div class="big">'+fmt(v.p/20*v.y,1)+' pack-year</div>';''')
tool('bmr','med','السعرات ومعدل الحرق','Mifflin-St Jeor حسب النشاط',[N('w','الوزن'),N('h','الطول'),N('a','العمر'),SEX,S('act','النشاط',[('خامل','1.2'),('خفيف','1.375'),('متوسط','1.55'),('عالي','1.725')])],r'''
if(need(v.w,v.h,v.a))return MISSING;const b=10*v.w+6.25*v.h-5*v.a+(v.sex==='m'?5:-161);return rows([['BMR',fmt(b,0)+' سعر'],['الاحتياج اليومي',fmt(b*v.act,0)+' سعر']]);''')
tool('nnt','med','NNT وتخفيض الخطر','من نسب الأحداث في مجموعتين',[N('c','نسبة الحدث في الضابطة %'),N('t','نسبة الحدث في العلاج %')],r'''
if(need(v.c,v.t))return MISSING;const arr=(v.c-v.t)/100;return rows([['ARR',fmt(arr*100,2)+'%'],['RRR',fmt((v.c-v.t)/v.c*100,1)+'%'],['RR',fmt(v.t/v.c,2)],['NNT',arr===0?'—':fmt(Math.abs(1/arr),1)+(arr<0?' (NNH)':'')]]);''')
tool('diag','med','حساسية ونوعية الاختبار','من جدول 2×2',[N('tp','إيجابي حقيقي TP'),N('fp','إيجابي كاذب FP'),N('fn','سلبي كاذب FN'),N('tn','سلبي حقيقي TN')],r'''
if(need(v.tp,v.fp,v.fn,v.tn))return MISSING;const se=v.tp/(v.tp+v.fn),sp=v.tn/(v.tn+v.fp),n=v.tp+v.fp+v.fn+v.tn;
return rows([['الحساسية',fmt(se*100,1)+'%'],['النوعية',fmt(sp*100,1)+'%'],['PPV',fmt(v.tp/(v.tp+v.fp)*100,1)+'%'],['NPV',fmt(v.tn/(v.tn+v.fn)*100,1)+'%'],['LR+',fmt(se/(1-sp),2)],['LR-',fmt((1-se)/sp,2)],['الدقة',fmt((v.tp+v.tn)/n*100,1)+'%'],['الانتشار',fmt((v.tp+v.fn)/n*100,1)+'%']]);''')
tool('orrr','med','Odds Ratio وRelative Risk','مع فاصل ثقة 95%',[N('a','تعرض + حدث'),N('b','تعرض + بدون حدث'),N('c','بدون تعرض + حدث'),N('d','بدون تعرض + بدون حدث')],r'''
if(need(v.a,v.b,v.c,v.d)||v.a*v.b*v.c*v.d===0)return 'أدخل أرقاماً موجبة في الخانات الأربع.';const or=v.a*v.d/(v.b*v.c),se=Math.sqrt(1/v.a+1/v.b+1/v.c+1/v.d);
const rr=(v.a/(v.a+v.b))/(v.c/(v.c+v.d)),ser=Math.sqrt(1/v.a-1/(v.a+v.b)+1/v.c-1/(v.c+v.d));
const ci=(x,s)=>fmt(Math.exp(Math.log(x)-1.96*s),2)+' - '+fmt(Math.exp(Math.log(x)+1.96*s),2);
return rows([['OR',fmt(or,2)+' ('+ci(or,se)+')'],['RR',fmt(rr,2)+' ('+ci(rr,ser)+')']]);''')
tool('samplesize','med','حجم العينة لنسبة','n = Z²·p(1−p)/d²',[N('p','النسبة المتوقعة %',50),N('d','هامش الخطأ %',5),S('z','مستوى الثقة',[('95%','1.96'),('99%','2.576'),('90%','1.645')]),N('pop','حجم المجتمع (اختياري)')],r'''
if(need(v.p,v.d))return MISSING;const p=v.p/100,d=v.d/100;let n=v.z*v.z*p*(1-p)/(d*d);if(!Number.isNaN(v.pop)&&v.pop>0)n=n/(1+(n-1)/v.pop);return '<div class="big">'+Math.ceil(n)+' مشارك</div>';''')
tool('descstat','med','إحصاء وصفي','المتوسط والوسيط والانحراف المعياري من قائمة أرقام',[T('x','الأرقام (مفصولة بمسافة أو فاصلة أو سطر)')],r'''
const a=v.x.split(/[\s,؛;]+/).map(Number).filter(x=>!Number.isNaN(x)&&x!==undefined);if(a.length<2)return 'أدخل رقمين على الأقل.';
const n=a.length,m=a.reduce((s,x)=>s+x,0)/n,s=[...a].sort((x,y)=>x-y),med=n%2?s[(n-1)/2]:(s[n/2-1]+s[n/2])/2,sd=Math.sqrt(a.reduce((t,x)=>t+(x-m)**2,0)/(n-1));
return rows([['العدد',n],['المجموع',fmt(m*n,3)],['المتوسط',fmt(m,3)],['الوسيط',fmt(med,3)],['الانحراف المعياري',fmt(sd,3)],['الخطأ المعياري',fmt(sd/Math.sqrt(n),3)],['أقل/أكبر',fmt(s[0],3)+' / '+fmt(s[n-1],3)]]);''')
tool('cyclecal','med','جدول دورات العلاج','تواريخ الدورات حسب طول الدورة',[D('s','تاريخ الدورة الأولى'),N('len','طول الدورة (يوم)',21),N('n','عدد الدورات',6),I('d','أيام داخل الدورة (مثال 1,8,15)','1')],r'''
if(!v.s||need(v.len,v.n))return MISSING;const days=v.d.split(/[,،\s]+/).map(Number).filter(x=>x>0);const o=[];
for(let i=0;i<v.n;i++){const st=new Date(v.s+'T00:00:00');st.setDate(st.getDate()+i*v.len);o.push(['دورة '+(i+1),days.map(x=>{const q=new Date(st);q.setDate(q.getDate()+x-1);return q.toLocaleDateString('ar-EG',{weekday:'short',day:'numeric',month:'short'})}).join(' ، ')])}
return rows(o);''')
tool('edd','med','موعد الولادة المتوقع','قاعدة Naegele من أول يوم لآخر دورة',[D('lmp','أول يوم لآخر دورة')],r'''
if(!v.lmp)return MISSING;const l=new Date(v.lmp+'T00:00:00'),e=new Date(l);e.setDate(e.getDate()+280);const ga=Math.floor((Date.now()-l)/864e5);
return rows([['الموعد المتوقع',e.toLocaleDateString('ar-EG',{dateStyle:'full'})],['عمر الحمل الآن',ga>=0&&ga<300?Math.floor(ga/7)+' أسبوع و '+ga%7+' يوم':'—']]);''')
tool('perfstat','med','مقياس ECOG وكارنوفسكي','مرجع سريع مع التحويل التقريبي',[S('e','ECOG',[('0','0'),('1','1'),('2','2'),('3','3'),('4','4')],'1')],r'''
const d={0:'نشيط تماماً بلا قيود (KPS 90-100)',1:'قيد على النشاط الشاق، يمشي ويعمل عملاً خفيفاً (KPS 70-80)',2:'يمشي ويعتني بنفسه، لا يعمل، في السرير أقل من 50% من اليوم (KPS 50-60)',3:'رعاية ذاتية محدودة، في السرير أو الكرسي أكثر من 50% (KPS 30-40)',4:'عاجز تماماً ملازم للسرير (KPS 10-20)'};return '<div class="big">ECOG '+v.e+'</div>'+d[v.e];''',live=True)
tool('bsaweightloss','med','نسبة فقدان الوزن','فقدان الوزن خلال فترة العلاج',[N('a','الوزن السابق'),N('b','الوزن الحالي')],r'''
if(need(v.a,v.b))return MISSING;const p=(v.a-v.b)/v.a*100;return '<div class="big">'+fmt(p,1)+'%</div>'+(p>=10?'<span class="bad">فقدان 10% أو أكثر مهم سريرياً</span>':p>=5?'<span class="warn">فقدان 5% أو أكثر</span>':'');''')
tool('temp','med','الحرارة مئوي وفهرنهايت','تحويل ثنائي الاتجاه',[N('c','مئوي'),N('f','فهرنهايت')],r'''
if(!Number.isNaN(v.c))return rows([['فهرنهايت',fmt(v.c*9/5+32,1)]]);if(!Number.isNaN(v.f))return rows([['مئوي',fmt((v.f-32)*5/9,1)]]);return MISSING;''')
tool('citevan','med','منسق مراجع فانكوفر','يجهز مرجعاً علمياً بنمط Vancouver',[I('au','المؤلفون (مثال: Smith J, Lee K)'),I('ti','عنوان البحث'),I('jo','المجلة'),I('yr','السنة'),I('vo','المجلد(العدد)'),I('pg','الصفحات'),I('doi','DOI اختياري')],r'''
let s=[v.au&&v.au.replace(/\.$/,'')+'.',v.ti&&v.ti.replace(/\.$/,'')+'.',v.jo&&v.jo+'.',[v.yr,v.vo].filter(Boolean).join(';')+(v.pg?':'+v.pg:'')+'.'].filter(Boolean).join(' ');if(v.doi)s+=' doi:'+v.doi;return esc(s);''')
