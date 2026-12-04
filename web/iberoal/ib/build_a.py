import base64,re
d=lambda f,m:f"data:{m};base64,"+base64.b64encode(open(f,'rb').read()).decode()
t=open('template.html').read()
a=t.split('<!-- ================= ')[1]
i=a.index('<header'); j=a.index('<main'); k=a.index('</main>')+7; e=a.index('</footer>')+9
header,start,footer=a[i:j],a[j:k],a[k:e]

# Cart: icon + badge, mini-cart dropdown on hover or click (focus-within)
old=re.search(r'<button class="bg-\[#FDBB25\][^>]*>Bestellung · 3 Kt\. · CHF 125\.34</button>',header).group(0)
line=lambda img,n,q,p:f'<li class="flex items-center gap-3 py-3"><img src="{{{{{img}}}}}" class="w-12 h-12 object-contain bg-[#FBF7EE] rounded-md p-1"><div class="flex-1 min-w-0"><p class="text-sm font-semibold truncate">{n}</p><p class="text-xs text-neutral-500">{q}</p></div><p class="text-sm font-bold whitespace-nowrap">{p}</p><button class="text-neutral-400 hover:text-red-600 text-xs" aria-label="Entfernen">✕</button></li>'
cart=f'''<div class="relative group">
        <button class="relative w-12 h-12 grid place-items-center rounded-full hover:bg-[#FBF3DC] focus:bg-[#FBF3DC]" aria-label="Bestellung, 3 Kartons" aria-haspopup="true">
          <svg class="w-7 h-7" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24"><path d="M3 4h2l2.4 11h11L21 7H6"/><circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/></svg>
          <span class="absolute top-0.5 right-0.5 min-w-[20px] h-5 px-1 rounded-full bg-[#FDBB25] text-[#212529] text-[11px] font-bold grid place-items-center ring-2 ring-white">3</span>
        </button>
        <div class="hidden group-hover:block group-focus-within:block absolute right-0 top-full pt-2 z-40 w-96">
          <div class="bg-white rounded-xl shadow-xl border border-[#E9E1CF] p-5">
            <div class="flex items-baseline justify-between"><p class="jf text-lg font-semibold">Ihre Bestellung</p><p class="text-xs text-neutral-500">3 Kartons · 2 Produkte</p></div>
            <ul class="divide-y divide-[#F1EADB] mt-2">{line('P2820','Fischbrühe Gallina Blanca 1 L','2 Kt. à 12 Stk.','CHF 102.96')}{line('P2902','Gefrusitos Grefutubo 95 g','1 Kt. à 12 Stk.','CHF 40.92')}</ul>
            <div class="border-t border-[#E9E1CF] pt-3 mt-1 flex justify-between text-sm"><span class="text-neutral-600">Total exkl. MWST</span><span class="jf text-xl font-bold">CHF 143.88</span></div>
            <p class="text-xs text-[#665E49] mt-2">🕘 Bis 9:00 bestellen → heute in Dübendorf abholen</p>
            <button class="w-full bg-[#FDBB25] hover:bg-[#F2AE12] rounded-md py-3 font-bold mt-4">Zur Bestellung</button>
            <a class="block text-center text-xs font-semibold text-[#A17001] mt-3">Vorschlag für Samstag hinzufügen (+14 Kt.)</a>
          </div>
        </div>
      </div>'''
header=header.replace(old,cart)

def nav(h,active):
    h=h.replace('<a class="border-b-2 border-[#FDBB25] pb-1">Start</a>','<a class="text-neutral-500">Start</a>')
    return h.replace(f'<a class="text-neutral-500">{active}',f'<a class="border-b-2 border-[#FDBB25] pb-1">{active}',1)

prods=[('P2820','Fischbrühe nach Hausmacherart Gallina Blanca 1 L','Karton à 12 · Art. 1001','51.48','4.29','4 Kt. am 28.11.',2),
       ('P2450','Fabada asturiana Litoral 435 g','Karton à 15 · Art. 101','84.00','5.60',None,0),
       ('P2829','Sobrasada de Mallorca mild Soler 150 g','Karton à 24 · Art. 1006','175.44','7.31','1 Kt. am 07.11.',0),
       ('P2900','Trinkschokolade Valor 1 L','Karton à 6 · Art. 1058','34.20','5.70',None,0),
       ('P2895','Ibérico-Schinken Altanza 80 g','Karton à 12 · Art. 1047','112.92','9.41','3 Kt. am 21.11.',0),
       ('P2902','Gefrusitos Grefutubo 95 g','Karton à 12 · Art. 1059','40.92','3.41','2 Kt. am 14.11.',1),
       ('P2880','Emaillierte Paellapfanne 40 cm','Karton à 3 · Art. 1034','54.12','18.04',None,0),
       ('P2859','Tiefe emaillierte Pfanne 36 cm','Karton à 2 · Art. 1025','32.94','16.47','3 Kt. am 21.11.',0)]
def card(p):
    img,n,meta,pk,ps,last,q=p
    btn=(f'<div class="flex items-center justify-between bg-[#FDBB25] rounded-md font-bold"><button class="w-10 h-10" aria-label="Weniger">−</button><span>{q} Kt.</span><button class="w-10 h-10" aria-label="Mehr">+</button></div>' if q
         else '<button class="w-full h-10 border border-[#212529] rounded-md text-sm font-bold hover:bg-[#212529] hover:text-white">+ Karton</button>')
    tag=f'<span class="absolute top-3 left-3 text-[10px] font-bold uppercase tracking-wider bg-[#FFF3D1] text-[#7A5600] rounded px-1.5 py-0.5">↻ {last}</span>' if last else ''
    return f'''<article class="bg-white rounded-xl p-4 flex flex-col relative">{tag}<img src="{{{{{img}}}}}" class="h-36 mx-auto object-contain mt-4"><p class="font-semibold leading-snug mt-3 text-sm">{n}</p><p class="text-xs text-neutral-500 mt-1">{meta}</p><p class="mt-auto pt-3"><span class="jf text-xl font-bold">CHF {pk}</span> <span class="text-xs text-neutral-500">/ Kt.</span></p><p class="text-xs text-neutral-500 mb-3">CHF {ps} / Stk.</p>{btn}</article>'''
kat=open('kategorie.html').read().replace('{{CARDS}}',''.join(card(p) for p in prods))
pro=open('produkt.html').read().replace('{{RELATED}}',''.join(card(p) for p in [prods[2],prods[1],prods[0],prods[6]]))

views=[('start','Start',nav(header,'Start'),start),('kategorie','Kategorie',nav(header,'Sortiment'),kat),('produkt','Produktseite',nav(header,'Sortiment'),pro)]
body=''.join(f'<div id="p{v}" class="v bg-[#F7F2E7] text-[#212529] min-h-screen">{h}{m}{footer}</div>' for v,_,h,m in views)
sw=''.join(f'<button data-v="{v}" class="sw px-3 py-1 rounded">{l}</button>' for v,l,_,_ in views)
head=t[:t.index('<body')]
page=head+f'''<body class="bg-[#F7F2E7]">
<div class="sticky top-0 z-50 bg-neutral-900 text-white text-sm"><div class="max-w-6xl mx-auto px-6 h-11 flex items-center gap-2"><span class="opacity-60 mr-2">Propuesta A · Seite:</span>{sw}</div></div>
{body}
<script>
const show=v=>{{document.querySelectorAll('.v').forEach(e=>e.classList.toggle('on',e.id==='p'+v));document.querySelectorAll('.sw').forEach(b=>b.className='sw px-3 py-1 rounded '+(b.dataset.v===v?'bg-[#E0B23C] text-black font-semibold':'hover:bg-white/10'));history.replaceState(null,'','#'+v);scrollTo(0,0)}};
document.querySelectorAll('.sw').forEach(b=>b.onclick=()=>show(b.dataset.v));
show((location.hash||'#start').slice(1));
</script></body></html>'''
page=page.replace('<title>Iberoal Pro – Propuestas A · B · C</title>','<title>Iberoal Pro – Propuesta A</title>')

# ---- Responsive (mobile) pass ----
def R(a,b,n=None):
    global page
    c=page.count(a); assert c and (n is None or c==n),(a[:70],c); page=page.replace(a,b)
R('max-w-6xl mx-auto px-6','max-w-6xl mx-auto px-4 md:px-6')
# header: wrap search to its own row on mobile
R('max-w-6xl mx-auto px-4 md:px-6 h-20 flex items-center gap-6','max-w-6xl mx-auto px-4 md:px-6 py-3 lg:py-0 lg:h-20 flex flex-wrap lg:flex-nowrap items-center gap-x-6 gap-y-3')
R('<img src="{{LOGO}}" alt="Iberoal Pro" class="h-12">','<img src="{{LOGO}}" alt="Iberoal Pro" class="h-10 lg:h-12">')
R('<input class="flex-1 border border-[#DDD5C3] rounded-md px-4 py-2.5 text-sm"','<input class="order-last lg:order-none w-full lg:w-auto lg:flex-1 border border-[#DDD5C3] rounded-md px-4 py-2.5 text-sm"')
R('<div class="relative group">','<div class="relative group ml-auto lg:ml-0">')
R('absolute right-0 top-full pt-2 z-40 w-96','absolute right-0 top-full pt-2 z-40 w-[calc(100vw-2rem)] max-w-sm')
# conditions band: one scrollable line on mobile
R('h-10 flex items-center gap-6 text-xs','h-10 flex items-center gap-6 text-xs overflow-x-auto whitespace-nowrap')
R('<div class="h-6"></div>','<div class="h-4 md:h-6"></div>')
# switcher label
R('<span class="opacity-60 mr-2">Propuesta A · Seite:</span>','<span class="opacity-60 mr-2 hidden sm:inline">Propuesta A · Seite:</span>')
# start page
R('<h1 class="jf text-4xl font-semibold mt-3 leading-tight">','<h1 class="jf text-3xl md:text-4xl font-semibold mt-3 leading-tight">')
R('<div class="p-8">','<div class="p-5 md:p-8">')
R('<div class="flex gap-10 mt-6">','<div class="flex gap-6 md:gap-10 mt-6">')
R('<div class="flex gap-3 mt-7">','<div class="flex flex-wrap gap-3 mt-7">')
R('<div class="bg-[#FBF7EE] border-l border-[#EFE6D2] p-6 grid grid-cols-3','<div class="bg-[#FBF7EE] border-t md:border-t-0 md:border-l border-[#EFE6D2] p-5 md:p-6 grid grid-cols-6 md:grid-cols-3')
# category page
R('<h1 class="jf text-4xl font-semibold mt-1">','<h1 class="jf text-3xl md:text-4xl font-semibold mt-1">')
R('<div class="flex flex-wrap gap-2 mt-5">','<div class="flex gap-2 mt-5 overflow-x-auto whitespace-nowrap -mx-4 px-4 md:mx-0 md:px-0 md:flex-wrap">')
R('<aside class="space-y-6 text-sm">','<aside class="hidden lg:block space-y-6 text-sm">')
R('<div class="flex items-center justify-between mb-4 text-sm">','<div class="flex items-center justify-between gap-2 mb-4 text-sm"><button class="lg:hidden flex items-center gap-2 bg-white border border-[#DDD5C3] rounded-md px-3 py-2 font-semibold">⚲ Filter</button>')
R('<span class="text-neutral-500 text-xs">8 von 118</span>','<span class="hidden sm:inline text-neutral-500 text-xs">8 von 118</span>')
R('<div class="grid sm:grid-cols-2 xl:grid-cols-4 gap-4">','<div class="grid grid-cols-2 xl:grid-cols-4 gap-3 md:gap-4">')
R('<img src="{{','<img src="{{')  # no-op guard
page=page.replace('class="h-36 mx-auto object-contain mt-4"','class="h-28 md:h-36 mx-auto object-contain mt-5"')
page=page.replace('<article class="bg-white rounded-xl p-4 flex flex-col relative">','<article class="bg-white rounded-xl p-3 md:p-4 flex flex-col relative">')
# product page
R('<h1 class="jf text-4xl font-semibold mt-2 leading-tight">','<h1 class="jf text-2xl md:text-4xl font-semibold mt-2 leading-tight">')
R('<div class="flex gap-8 px-6 border-b border-[#EFE6D2] text-sm font-semibold">','<div class="flex gap-6 md:gap-8 px-4 md:px-6 border-b border-[#EFE6D2] text-sm font-semibold overflow-x-auto whitespace-nowrap">')
R('<div class="grid md:grid-cols-[2fr_1fr] gap-8 p-6','<div class="grid md:grid-cols-[2fr_1fr] gap-8 p-4 md:p-6')
R('<div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-4">','<div class="grid grid-cols-2 lg:grid-cols-4 gap-3 md:gap-4">')
R('<div class="bg-white rounded-xl p-6">','<div class="bg-white rounded-xl p-4 md:p-6">')
R('<p class="jf text-3xl font-bold">CHF 112.92','<p class="jf text-2xl md:text-3xl font-bold">CHF 112.92')
# bottom tab bar on mobile, one per view with its active item
I={'Start':'<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/>',
   'Sortiment':'<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
   'Nachbestellung':'<path d="M20 12a8 8 0 1 1-2.3-5.6M20 4v5h-5"/>',
   'Bestellungen':'<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/>',
   'Konto':'<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>'}
def tabbar(active):
    items=''.join(f'<a class="flex flex-col items-center gap-0.5 py-2 {"text-[#A17001] font-bold" if k==active else "text-neutral-500"}"><span class="relative"><svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">{p}</svg>{"<span class=\"absolute -top-1 -right-2 w-4 h-4 rounded-full bg-[#A17001] text-white text-[9px] grid place-items-center\">1</span>" if k=="Nachbestellung" else ""}</span><span class="text-[10px]">{k}</span></a>' for k,p in I.items())
    return f'<nav class="lg:hidden fixed bottom-0 inset-x-0 z-40 bg-white border-t border-[#E9E1CF] grid grid-cols-5 pb-[env(safe-area-inset-bottom)]" aria-label="Hauptnavigation">{items}</nav>'
for v,act in [('start','Start'),('kategorie','Sortiment'),('produkt','Sortiment')]:
    R(f'<div id="p{v}" class="v bg-[#F7F2E7] text-[#212529] min-h-screen">',f'<div id="p{v}" class="v bg-[#F7F2E7] text-[#212529] min-h-screen pb-16 lg:pb-0">{tabbar(act)}',1)

R('<p class="text-sm text-neutral-500">118 Produkte</p>','<p class="hidden sm:block text-sm text-neutral-500 whitespace-nowrap">118 Produkte</p>')
R('<div class="relative aspect-square grid place-items-center">','<div class="relative aspect-[4/3] md:aspect-square grid place-items-center">')
R('class="max-h-full object-contain"','class="absolute inset-0 w-full h-full object-contain"')
R('<span class="text-xs font-semibold text-green-700 bg-green-50 rounded-full px-2.5 py-1">','<span class="shrink-0 whitespace-nowrap text-xs font-semibold text-green-700 bg-green-50 rounded-full px-2.5 py-1">')
R('<button class="bg-[#FDBB25] hover:bg-[#F2AE12] font-bold rounded-md px-6 py-3">Alles bestellen</button>','<button class="w-full sm:w-auto bg-[#FDBB25] hover:bg-[#F2AE12] font-bold rounded-md px-6 py-3">Alles bestellen</button>')
R('<button class="border border-[#A17001] text-[#A17001] font-semibold rounded-md px-6 py-3">Vorschlag prüfen</button>','<button class="w-full sm:w-auto border border-[#A17001] text-[#A17001] font-semibold rounded-md px-6 py-3">Vorschlag prüfen</button>')

open('a-src.html','w').write(page)
