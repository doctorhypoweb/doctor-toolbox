TX=T('x','النص')
tool('wordcount','txt','عداد الكلمات والحروف','كلمات وحروف وجمل وزمن القراءة',[T('x','الصق النص هنا')],r'''
const t=v.x;const w=(t.trim().match(/\S+/g)||[]).length;return rows([['الكلمات',w],['الحروف',t.length],['بدون مسافات',t.replace(/\s/g,'').length],['الجمل',(t.match(/[.!?؟]+/g)||[]).length],['الفقرات',t.split(/\n\s*\n/).filter(x=>x.trim()).length],['زمن القراءة',fmt(w/200,1)+' دقيقة'],['زمن الإلقاء',fmt(w/130,1)+' دقيقة']]);''',live=True,btn='تحليل')
tool('tashkeel','txt','حذف التشكيل والتطويل','ينظف النص العربي من الحركات والكشيدة',[TX,K('hamza','توحيد الهمزات (أ إ آ ← ا)')],r'''
let s=v.x.replace(/[\u064B-\u065F\u0670\u06D6-\u06ED]/g,'').replace(/\u0640/g,'');if(v.hamza)s=s.replace(/[أإآ]/g,'ا');return esc(s);''',btn='نظف')
tool('case','txt','تغيير حالة الأحرف','كبيرة وصغيرة وعنوان للنصوص الإنجليزية',[TX,S('m','النوع',[('UPPER','u'),('lower','l'),('Title Case','t'),('Sentence case','s')])],r'''
const s=v.x;let o=v.m==='u'?s.toUpperCase():v.m==='l'?s.toLowerCase():v.m==='t'?s.toLowerCase().replace(/(^|\s)\S/g,c=>c.toUpperCase()):s.toLowerCase().replace(/(^\s*|[.!?]\s+)([a-z])/g,(m,a,b)=>a+b.toUpperCase());return esc(o);''',btn='حوّل')
tool('dedupe','txt','حذف الأسطر المكررة','يحذف التكرار ويحافظ على الترتيب',[TX,K('trim','تجاهل المسافات الزائدة',True)],r'''
const seen=new Set();const o=[];v.x.split('\n').forEach(l=>{const k=v.trim?l.trim():l;if(k&&!seen.has(k)){seen.add(k);o.push(k)}});return esc(o.join('\n'))+'<br><br>بقي '+o.length+' سطر.';''',btn='نظف')
tool('sortlines','txt','ترتيب الأسطر','أبجدي أو عكسي أو عشوائي أو بالطول',[TX,S('m','الترتيب',[('أبجدي','a'),('عكسي','z'),('عشوائي','r'),('بالطول','l'),('عكس الأسطر','v')])],r'''
let a=v.x.split('\n').filter(x=>x.trim());if(v.m==='a')a.sort((x,y)=>x.localeCompare(y,'ar'));else if(v.m==='z')a.sort((x,y)=>y.localeCompare(x,'ar'));else if(v.m==='l')a.sort((x,y)=>x.length-y.length);else if(v.m==='v')a.reverse();else a.sort(()=>Math.random()-.5);return esc(a.join('\n'));''',btn='رتب')
tool('findrep','txt','بحث واستبدال','نصي أو بتعبير نمطي',[TX,I('f','ابحث عن'),I('r','استبدل بـ'),K('re','تعبير نمطي Regex'),K('ci','تجاهل حالة الأحرف')],r'''
if(!v.f)return 'أدخل نص البحث.';const re=new RegExp(v.re?v.f:v.f.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),'g'+(v.ci?'i':''));const c=(v.x.match(re)||[]).length;return esc(v.x.replace(re,v.r))+'<br><br>عدد الاستبدالات: '+c;''',btn='نفّذ')
tool('cleanspaces','txt','تنظيف المسافات والأسطر','يحذف المسافات المكررة والأسطر الفارغة الزائدة',[TX,K('lines','حذف كل الأسطر الفارغة')],r'''
let s=v.x.replace(/[ \t\u00A0]+/g,' ').replace(/ *\n */g,'\n').trim();s=v.lines?s.replace(/\n+/g,'\n'):s.replace(/\n{3,}/g,'\n\n');return esc(s);''',btn='نظف')
tool('arabicdigits','txt','تحويل الأرقام عربي/هندي','٠١٢ ⇄ 012',[TX,S('m','الاتجاه',[('إلى هندية ٠١٢','h'),('إلى إنجليزية 012','e')])],r'''
return esc(v.m==='h'?v.x.replace(/[0-9]/g,d=>AR[d]):v.x.replace(/[٠-٩]/g,d=>AR.indexOf(d)).replace(/[۰-۹]/g,d=>'۰۱۲۳۴۵۶۷۸۹'.indexOf(d)));''',btn='حوّل')
tool('numwords','txt','الرقم إلى كلمات بالعربية','يكتب المبلغ حروفاً',[N('n','الرقم (عدد صحيح)')],r'''
if(need(v.n))return MISSING;return '<div class="big">'+numAr(v.n)+'</div>';''',live=True)
tool('reverse','txt','عكس النص','عكس الحروف أو الكلمات',[TX,S('m','النوع',[('الحروف','c'),('الكلمات','w')])],r'''
return esc(v.m==='c'?[...v.x].reverse().join(''):v.x.split(/\s+/).reverse().join(' '));''',btn='اعكس')
tool('lorem','txt','نص تجريبي Lorem Ipsum','فقرات عربية أو لاتينية لتصميم المواقع',[N('n','عدد الفقرات',3),S('l','اللغة',[('عربي','a'),('لاتيني','l')])],r'''
const A='هذا نص تجريبي يستخدم لتجربة شكل المحتوى داخل التصميم قبل إضافة النص الحقيقي. يمكن استبداله بأي نص مناسب للصفحة أو المقال أو المنشور. الهدف هو معرفة شكل الخطوط والمسافات وتوزيع العناصر بشكل مريح للقارئ.';const L='Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip.';
return Array.from({length:Math.min(20,v.n||1)},()=>v.l==='a'?A:L).join('\n\n');''',btn='ولّد')
tool('hashtags','soc','مولد الهاشتاجات','يحول الكلمات إلى هاشتاجات جاهزة',[T('x','كلمات أو عبارات (سطر لكل واحدة)'),K('lim','حد أقصى 10 هاشتاج',True)],r'''
let a=v.x.split(/[\n,،]+/).map(s=>'#'+s.trim().replace(/[^\p{L}\p{N}\s_]/gu,'').replace(/\s+/g,'_')).filter(s=>s.length>1);if(v.lim)a=a.slice(0,10);return esc(a.join(' '));''',btn='ولّد')
tool('md2html','txt','ماركداون إلى HTML','لتجهيز المقالات لووردبريس',[T('x','Markdown','# عنوان\n\nنص **عريض** و*مائل*\n\n- نقطة 1\n- نقطة 2\n\n[رابط](https://example.com)')],r'''
const lines=v.x.split('\n');let h='',ul=false;const inl=s=>esc(s).replace(/\*\*(.+?)\*\*/g,'<strong>$1</strong>').replace(/\*(.+?)\*/g,'<em>$1</em>').replace(/`(.+?)`/g,'<code>$1</code>').replace(/\[(.+?)\]\((https?:[^)\s]+)\)/g,'<a href="$2">$1</a>');
for(const l of lines){let m;if(m=l.match(/^(#{1,6})\s+(.*)/)){if(ul){h+='</ul>\n';ul=false}h+='<h'+m[1].length+'>'+inl(m[2])+'</h'+m[1].length+'>\n'}else if(m=l.match(/^[-*]\s+(.*)/)){if(!ul){h+='<ul>\n';ul=true}h+='<li>'+inl(m[1])+'</li>\n'}else if(l.trim()===''){if(ul){h+='</ul>\n';ul=false}}else{if(ul){h+='</ul>\n';ul=false}h+='<p>'+inl(l)+'</p>\n'}}if(ul)h+='</ul>\n';
return '<b>الكود:</b><pre style="direction:ltr;white-space:pre-wrap">'+esc(h)+'</pre><b>المعاينة:</b><div style="background:var(--card);padding:10px">'+h+'</div>';''',btn='حوّل')
tool('html2text','txt','HTML إلى نص','يزيل الوسوم ويحفظ الفقرات',[T('x','كود HTML')],r'''
const d=new DOMParser().parseFromString(v.x.replace(/<\/(p|div|h\d|li|br)>/gi,'$&\n'),'text/html');return esc(d.body.textContent.replace(/\n{3,}/g,'\n\n').trim());''',btn='حوّل')
tool('charlimit','soc','حدود الحروف في المنصات','تحقق من طول المنشور لكل منصة',[T('x','نص المنشور')],r'''
const n=[...v.x].length;const P=[['فيسبوك (منشور)',63206],['فيسبوك (يظهر قبل "عرض المزيد" تقريباً)',480],['تليجرام (رسالة)',4096],['تليجرام (تعليق على صورة)',1024],['إنستجرام',2200],['X تويتر',280],['واتساب (حالة)',700],['لينكدإن',3000],['عنوان SEO',60],['وصف SEO',160]];
return '<div class="big">'+n+' حرف</div>'+rows(P.map(p=>[p[0],n<=p[1]?'<span class="ok">✓ '+(p[1]-n)+' متبقي</span>':'<span class="bad">✗ زيادة '+(n-p[1])+'</span>']));''',live=True,btn='افحص')
tool('tgfmt','soc','تنسيق تليجرام وواتساب','يحوّل النص لتنسيق HTML لتليجرام أو رموز واتساب',[T('x','النص'),S('m','المنصة',[('تليجرام: عريض','tb'),('تليجرام: مائل','ti'),('تليجرام: كود','tc'),('واتساب: عريض','wb'),('واتساب: مائل','wi'),('واتساب: مشطوب','ws'),('واتساب: كود','wc')])],r'''
const m={tb:['<b>','</b>'],ti:['<i>','</i>'],tc:['<code>','</code>'],wb:['*','*'],wi:['_','_'],ws:['~','~'],wc:['```','```']}[v.m];return esc(v.x.split('\n').map(l=>l.trim()?m[0]+l+m[1]:l).join('\n'));''',btn='نسّق')
tool('postbuilder','soc','قالب منشور طبي توعوي','يبني منشوراً منظماً: عنوان، معلومة، نصيحة، تنبيه',[I('t','العنوان'),T('i','المعلومة الأساسية'),T('tip','نصائح (سطر لكل نصيحة)'),I('cta','دعوة للتفاعل','شارك المنشور ليستفيد غيرك'),I('h','هاشتاجات','#صحة #أورام')],r'''
const tips=v.tip.split('\n').filter(x=>x.trim()).map(x=>'✅ '+x.trim()).join('\n');return esc('🔹 '+v.t+'\n\n'+v.i+(tips?'\n\n'+tips:'')+'\n\n⚠️ المعلومات للتوعية ولا تغني عن استشارة الطبيب.\n\n'+v.cta+'\n'+v.h);''',btn='ابنِ')
tool('emoji','soc','لوحة الإيموجي','اضغط لنسخ إيموجي مفيد للمحتوى الطبي والسوشيال',[],r'''
const E='🩺 💊 💉 🧬 🔬 🏥 ❤️ 🫀 🫁 🧠 🦠 🎗️ 🩸 🌡️ ✅ ❌ ⚠️ 📌 📍 📢 🔔 ⭐ 🔥 💡 📚 🎓 👨‍⚕️ 👩‍⚕️ 🙏 💪 🌿 🍎 🥗 🏃 😴 ➡️ ⬅️ 🔗 📅 ⏰ 🎥 📷 💬 👍 👏 🎉 ✨'.split(' ');
const d=document.createElement('div');E.forEach(e=>{const b=document.createElement('button');b.className='sec';b.style.fontSize='1.5rem';b.textContent=e;b.onclick=()=>copyText(e);d.appendChild(b)});return d;''',live=True)
tool('titles','txt','مولد عناوين المقالات','قوالب عناوين جاهزة تجذب القارئ',[I('k','الموضوع (مثال: سرطان الثدي)')],r'''
if(!v.k.trim())return 'اكتب الموضوع.';const k=v.k.trim();const t=['كل ما تريد معرفته عن '+k,'5 معلومات مهمة عن '+k+' لا يعرفها الكثيرون','أسئلة شائعة حول '+k+' يجيب عنها الطبيب','هل '+k+' خطير؟ الحقيقة كاملة','أعراض '+k+': متى تذهب إلى الطبيب؟','أخطاء شائعة في التعامل مع '+k,'دليلك المبسط إلى '+k,'الفرق بين الخرافة والحقيقة في '+k,'كيف تتعايش مع '+k+'؟ نصائح عملية',''+k+': الأسباب والتشخيص والعلاج'];return t.map(esc).join('\n');''',btn='ولّد')
tool('keyword','web','كثافة الكلمات المفتاحية','أكثر الكلمات تكراراً في المقال',[T('x','نص المقال'),N('min','أقل طول للكلمة',3)],r'''
const w=(v.x.toLowerCase().replace(/[\u064B-\u065F]/g,'').match(/[\p{L}\p{N}]+/gu)||[]).filter(x=>x.length>=(v.min||3));const m={};w.forEach(x=>m[x]=(m[x]||0)+1);const a=Object.entries(m).sort((x,y)=>y[1]-x[1]).slice(0,25);return rows(a.map(x=>[esc(x[0]),x[1]+' ('+fmt(x[1]/w.length*100,1)+'%)']),['الكلمة','التكرار']);''',btn='حلل')
tool('textdiff','txt','مقارنة نصين','يوضح الأسطر المضافة والمحذوفة',[T('a','النص الأصلي'),T('b','النص الجديد')],r'''
const a=v.a.split('\n'),b=v.b.split('\n');const A=new Set(a),B=new Set(b);return a.filter(x=>!B.has(x)).map(x=>'<div class="bad">− '+esc(x)+'</div>').join('')+b.filter(x=>!A.has(x)).map(x=>'<div class="ok">+ '+esc(x)+'</div>').join('')||'النصان متطابقان بالأسطر.';''',btn='قارن')
tool('speak','txt','قراءة النص صوتياً','يقرأ النص بصوت الجهاز (عربي أو إنجليزي)',[T('x','النص'),S('l','اللغة',[('عربي','ar-EG'),('عربي سعودي','ar-SA'),('إنجليزي','en-US')]),R('r','السرعة',10,5,20)],r'''
speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(v.x);u.lang=v.l;u.rate=v.r/10;speechSynthesis.speak(u);return 'جاري القراءة... (يعتمد على الأصوات المثبتة في جهازك)';''',btn='▶ اقرأ')
tool('dictate','txt','الإملاء الصوتي','حوّل صوتك إلى نص (يحتاج Chrome وإنترنت)',[S('l','اللغة',[('عربي مصري','ar-EG'),('عربي','ar-SA'),('English','en-US')])],r'''
const SR=window.SpeechRecognition||window.webkitSpeechRecognition;if(!SR)return 'المتصفح لا يدعم الإملاء، استخدم Chrome.';const r=new SR();r.lang=v.l;r.interimResults=false;const o=document.createElement('div');o.textContent='🎤 تكلم الآن...';r.onresult=e=>{o.textContent=[...e.results].map(x=>x[0].transcript).join(' ')};r.onerror=e=>{o.textContent='خطأ: '+e.error};r.start();return o;''',btn='🎤 ابدأ التسجيل')
tool('slug','web','مولد الروابط Slug','يحول العنوان لرابط صالح للمواقع',[I('x','العنوان'),K('en','حروف إنجليزية فقط')],r'''
let s=v.x.trim().toLowerCase().replace(/[\u064B-\u065F]/g,'').replace(/[^\p{L}\p{N}\s-]/gu,'');if(v.en)s=s.replace(/[^a-z0-9\s-]/g,'');return esc(s.trim().replace(/\s+/g,'-'));''',live=True)
