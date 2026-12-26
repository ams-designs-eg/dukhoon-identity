# -*- coding: utf-8 -*-
STAR = ('<svg viewBox="0 0 100 100" fill="none" aria-hidden="true">'
        '<rect x="21" y="21" width="58" height="58" stroke="{c}" stroke-width="2.2"/>'
        '<rect x="21" y="21" width="58" height="58" stroke="{c}" stroke-width="2.2" transform="rotate(45 50 50)"/>'
        '<circle cx="50" cy="50" r="3.2" fill="{c}"/></svg>')

PAL = [
 ("ليل العود","#14100D","الخلفيات والعبوات الداكنة"),
 ("دُخان","#2B2320","الأسطح الثانوية"),
 ("ذهب عتيق","#C2A05A","الشعار والتفاصيل"),
 ("عنبر","#8A4B32","لمسات موسمية"),
 ("رمل","#E7D9C3","الفواصل والخلفيات"),
 ("لبن","#F7F2E9","الخلفية الأساسية"),
]

def swatch(n,h,u):
    return (f'<div class="sw"><div class="sw__c" style="background:{h}"></div>'
            f'<div class="sw__t"><div class="sw__n">{n}</div><div class="sw__h">{h}</div>'
            f'<div class="sw__u">{u}</div></div></div>')

def app(cap, meta, inner):
    return (f'<div class="app"><div class="app__cap"><b>{cap}</b><span>{meta}</span></div>'
            f'{inner}</div>')

card = f'''<div class="mk mk--card"><span class="hair"></span>
  <div class="k">DUKHOON · الرياض</div>
  <div class="mid">{STAR.format(c="#C2A05A")}
    <div class="nm">بخور ملكي</div>
    <div class="sub">عود كمبودي · عنبر · مسك أبيض</div>
    <div class="pr">٢٤٠ ر.س</div>
  </div>
  <div class="foot"><span>٥٠ جرام</span><span>حضرة فاخرة</span></div>
</div>'''

ig = f'''<div class="mk mk--ig"><span class="hair"></span>
  <div>
    <div class="w">دُخون</div>
    <div class="l">DUKHOON</div>
    <div class="t">أثرٌ يبقى</div>
  </div>
  <div class="tag">بخور · عود · دهن عود</div>
</div>'''

lab = f'''<div class="mk mk--lab">
  <div>
    <div class="nm">عود كمبودي</div>
    <div class="sub">دُخون — مجموعة العود الفاخر</div>
    <div class="rows"><b>المكوّنات:</b> رقائق عود كمبودي، عنبر، مسك أبيض<br>
      <b>الوزن الصافي:</b> ٥٠ جم · <b>الدفعة:</b> ٢٠٢٦/٠٤</div>
  </div>
  <div class="side">{STAR.format(c="#8A4B32")}
    <div class="bar"></div>
    <div class="iso">صنع في السعودية</div>
  </div>
</div>'''

ban = f'''<div class="mk mk--ban"><span class="hair"></span>
  <div class="l">{STAR.format(c="#C2A05A")}
    <div class="h">عود وبخور فاخر</div>
    <div class="s">مجموعة ٢٠٢٦ · توصيل داخل المملكة</div>
  </div>
  <div class="cta">تسوّق الآن</div>
</div>'''

HTML = f'''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>دُخون — هوية بصرية كاملة | نموذج AMS Designs</title>
<meta name="description" content="هوية بصرية كاملة لعلامة بخور وعود سعودية: شعار، لوحة ألوان، خطوط، وتطبيقات — نموذج من AMS Designs.">
<meta name="theme-color" content="#14100d">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Aref+Ruqaa:wght@400;700&family=Almarai:wght@300;400;700;800&family=Cormorant+Garamond:wght@300;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>

<nav class="nav" id="nav"><div class="wrap nav__in">
  <a class="nav__b" href="#top">{STAR.format(c="#C2A05A")} دُخون</a>
  <div class="nav__l">
    <a href="#logo">الشعار</a><a href="#colors">الألوان</a><a href="#type">الخطوط</a>
    <a href="#apps">التطبيقات</a><a href="dukhoon-identity.pdf">دليل الهوية PDF</a>
  </div>
</div></nav>

<header class="hero" id="top">
  <div class="hero__grain"></div><div class="hero__ring"></div><div class="hero__ring"></div>
  <div class="hero__in">
    <div class="hero__mark">{STAR.format(c="#C2A05A")}</div>
    <p class="hero__eb">هوية بصرية كاملة · ٢٠٢٦</p>
    <h1 class="hero__name">دُخون</h1>
    <p class="hero__lat">DUKHOON</p>
    <div class="hero__rule"></div>
    <p class="hero__tag">بخور وعود من الرياض · أثرٌ يبقى</p>
  </div>
  <div class="hero__meta"><span>AMS DESIGNS · نموذج</span><span>VISUAL IDENTITY</span></div>
</header>

<main>
<section class="sec" id="logo"><div class="wrap">
  <div class="sec__hd"><span class="n">01</span><h2>الشعار</h2><span class="ln"></span></div>
  <p class="sec__lead">علامة هندسية من نجمة ثمانية — رمز الختم والضيافة في الخليج — مع كلمة «دُخون» بخط الرقعة.
  الشعار يعمل بخلفية داكنة أو فاتحة، أفقيًا أو رأسيًا، وبنسخته المفردة للعبوات الصغيرة.</p>
  <div class="logo-grid">
    <div class="tile tile--dark"><div class="lock">{STAR.format(c="#C2A05A")}<div><div class="w">دُخون</div><div class="s">DUKHOON</div></div></div>
      <span class="tile__cap">الأساسي — خلفية داكنة</span></div>
    <div class="tile"><div class="stack">{STAR.format(c="#8A4B32")}<div class="w">دُخون</div></div>
      <span class="tile__cap">رأسي — خلفية فاتحة</span></div>
    <div class="tile tile--dark"><div class="mono">{STAR.format(c="#C2A05A")}</div>
      <span class="tile__cap">العلامة المفردة</span></div>
  </div>
  <div class="rules">
    <div class="rule"><i>✓</i><span><b>مساحة أمان:</b> حافظ على مسافة تساوي نصف عرض النجمة حول الشعار في كل الاتجاهات.</span></div>
    <div class="rule"><i>✕</i><span><b>ممنوع:</b> لا تُدوّر الشعار، لا تُغيّر لونه خارج لوحة الهوية، ولا تضعه فوق صورة مزدحمة.</span></div>
  </div>
</div></section>

<section class="sec" id="colors"><div class="wrap">
  <div class="sec__hd"><span class="n">02</span><h2>لوحة الألوان</h2><span class="ln"></span></div>
  <p class="sec__lead">ستة ألوان فقط: أسود عود عميق يحمل الفخامة، ذهب عتيق للتفاصيل، وعنبر دافئ يكسر الجمود. الخلفية الأساسية لبن فاتح حتى يبقى النص مقروءًا.</p>
  <div class="pal">{"".join(swatch(*x) for x in PAL)}</div>
</div></section>

<section class="sec" id="type"><div class="wrap">
  <div class="sec__hd"><span class="n">03</span><h2>الخطوط</h2><span class="ln"></span></div>
  <p class="sec__lead">خطان فقط: خط عرض عربي كلاسيكي للعناوين، وخط نصي حديث للنصوص والأسعار وواجهة المتجر. اللاتيني يكمّل الشعار ولا ينافسه.</p>
  <div class="type-grid">
    <div class="type">
      <div class="k">خط العناوين</div>
      <div class="f"><b>Aref Ruqaa</b> — للشعار والعناوين الكبيرة · 44 / 32 pt</div>
      <div class="spec-d">دُخون · أثرٌ يبقى</div>
      <div class="spec-t">بخور وعود من الرياض، يُحضَّر على مهل ويُقدَّم كهدية.</div>
    </div>
    <div class="type">
      <div class="k">خط النصوص واللاتيني</div>
      <div class="f"><b>Almarai</b> 400 / 700 للنصوص والأسعار · <b>Cormorant Garamond</b> للشعار اللاتيني</div>
      <div class="spec-t">أسعار واضحة، أسماء منتجات بسيطة، ونصوص قصيرة على بطاقة المنتج.</div>
      <div class="spec-l">DUKHOON</div>
      <div class="spec-s">ABCDEFGHIJKLMNOPQRSTUVWXYZ · 0123456789</div>
    </div>
  </div>
</div></section>

<section class="sec" id="apps"><div class="wrap">
  <div class="sec__hd"><span class="n">04</span><h2>التطبيقات</h2><span class="ln"></span></div>
  <p class="sec__lead">أربع تطبيقات تُظهر الهوية على أرض الواقع: بطاقة منتج، منشور إنستغرام، ملصق عبوة، وبانر متجر سلة.</p>
  <div class="apps">
    {app("بطاقة منتج","4:5 · متجر سلة", card)}
    {app("منشور إنستغرام","1:1 · 1080px", ig)}
    {app("ملصق عبوة","5:3 · ٥٠ جم", lab)}
    {app("بانر متجر سلة","3:1 · 1200×400", ban)}
  </div>
</div></section>
</main>

<footer class="ft"><div class="wrap">
  <div class="ft__in">
    <div>
      <div class="ft__w">دُخون</div>
      <p class="ft__p">هوية بصرية كاملة: شعار، لوحة ألوان بأكوادها، خطوط، وأربعة تطبيقات جاهزة. دليل الهوية بصيغة PDF جاهز للعرض على العميل.</p>
    </div>
    <a class="ft__b" href="dukhoon-identity.pdf">تحميل دليل الهوية PDF · A4</a>
  </div>
  <div class="ft__bar">
    <span>نموذج تجريبي — تصميم AMS Designs · الأسماء والأسعار لأغراض العرض</span>
    <span>© ٢٠٢٦</span>
  </div>
</div></footer>

<script src="assets/app.js"></script>
</body></html>'''
open('index.html','w',encoding='utf-8').write(HTML)
print('bytes',len(HTML))
