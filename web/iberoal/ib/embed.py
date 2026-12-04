import base64,re
d=lambda f,m:f"data:{m};base64,"+base64.b64encode(open(f,'rb').read()).decode()
h=open('a-src.html').read()
fonts=''.join(f"@font-face{{font-family:'{n}';font-weight:100 900;src:url({d(f,'font/woff2')}) format('woff2')}}" for n,f in [('Josefin Sans','JosefinSans-400.woff2'),('Montserrat','Montserrat-400.woff2')])
h=h.replace('{{FONTS}}',fonts).replace('{{CSS}}',open('out-a.css').read()).replace('{{LOGO}}',d('logo.png','image/png')).replace('{{P2895L}}',d('p2895-l.jpg','image/jpeg'))
for i in ['2820','2859','2902','2895','2450','2829','2880','2900']: h=h.replace('{{P'+i+'}}',d(f'p{i}.jpg','image/jpeg'))
assert not re.findall(r'\{\{\w+\}\}',h)
open('../iberoal-pro-a.html','w').write(h); print('built')
