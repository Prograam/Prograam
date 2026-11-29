MONO="ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"
SANS="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
BG,PANEL,LINE,TXT,DIM="#FBFAFF","#F0EDFF","#E4E1F5","#1D1B3A","#5C5A7E"
G,C,V,A="#12A66B","#5B3DF5","#5B3DF5","#1D1B3A"
def t(x,y,s,size=14,fill=TXT,font=MONO,extra=""):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}" {extra}>{s}</text>'
def svg(w,h,label,body,css=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">
<style>{css}
@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}</style>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="{BG}" stroke="{TXT}"/>
{body}
</svg>'''

# HERO
css='''.in{animation:in .6s ease both}@keyframes in{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
.cur{animation:bl 1s steps(1) infinite}@keyframes bl{50%{opacity:0}}
.flow{stroke-dasharray:6 8;animation:fl 1s linear infinite}@keyframes fl{to{stroke-dashoffset:-14}}
.glow{animation:gl 6s ease-in-out infinite}@keyframes gl{0%,100%{stroke-opacity:.25}12%{stroke-opacity:1}30%{stroke-opacity:.25}}'''
b=f'<path d="M1 44H899" stroke="{LINE}"/>'
for i,c in enumerate(["#5B3DF5","#FFD84D","#12A66B"]): b+=f'<circle cx="{26+i*20}" cy="23" r="6" fill="{c}"/>'
b+=t(450,28,"rohan@prograam: ~/profile",13,DIM,extra='text-anchor="middle"')
b+=f'<g class="in">{t(40,84,"$ whoami",15,G)}</g>'
b+=f'<g class="in" style="animation-delay:.3s">{t(38,138,"Rohan Sahu",48,TXT,SANS,"font-weight=\"800\"")}</g>'
b+=f'<g class="in" style="animation-delay:.6s">{t(40,172,"Full Stack Developer  ·  Test Automation  ·  CI/CD",17,C)}</g>'
b+=f'<g class="in" style="animation-delay:.9s">{t(40,200,"I build it, I test it, I automate the way it ships.",16,DIM,SANS)}</g>'
b+=f'<rect class="cur" x="382" y="186" width="9" height="17" fill="{C}"/>'
b+=f'<path class="flow" d="M130 270H770" stroke="{C}" stroke-width="2" fill="none"/>'
for i,(n,s,c) in enumerate([("CODE","React · Node",C),("TEST","Playwright",V),("BUILD","Docker",A),("SHIP","GH Actions",G)]):
    x=40+i*220
    b+=f'<rect x="{x}" y="240" width="160" height="62" rx="12" fill="{PANEL}"/><rect class="glow" style="animation-delay:{i*1.5}s" x="{x}" y="240" width="160" height="62" rx="12" fill="none" stroke="{c}" stroke-width="2"/>'
    b+=t(x+80,266,n,15,c,extra='text-anchor="middle" font-weight="700"')+t(x+80,288,s,12,DIM,extra='text-anchor="middle"')
open("assets/hero.svg","w").write(svg(900,330,"Rohan Sahu, Full Stack Developer. Code, test, build, ship.",b,css))

# PROJECT CARDS
css='.p{animation:p 2s ease-in-out infinite}@keyframes p{50%{opacity:.25}}'
def card(file,name,sub,lines,metric,mlabel,tags,c):
    b=f'<rect x="24" y="1" width="80" height="4" fill="#FFD84D"/><circle class="p" cx="404" cy="40" r="5" fill="#FFD84D"/>'
    b+=t(24,48,name,25,TXT,SANS,'font-weight="800"')+t(24,73,sub,13,c)
    for i,l in enumerate(lines): b+=t(24,106+i*21,l,14,DIM,SANS)
    b+=f'<rect x="24" y="162" width="392" height="62" rx="10" fill="{PANEL}"/>'
    b+=t(220,190,metric,20,c,extra='text-anchor="middle" font-weight="700"')+t(220,211,mlabel,12,DIM,SANS,'text-anchor="middle"')
    b+=t(24,254,tags,12,TXT)
    open(f"assets/{file}.svg","w").write(svg(440,276,f"{name}: {sub}. {metric} {mlabel}",b,css))
card("scaffoldqa","ScaffoldQA","automation project scaffolding CLI",["One CLI to set up a QA automation project:","folders, reporting, env config and CI/CD."],"hours → minutes","environment setup time","Node · TypeScript · Playwright · Cypress",V)
card("vidchatterx","VidChatterX","real-time social web app",["Real-time messaging with secure auth","and session management."],"&lt;100 ms · 50+ users","message latency · concurrent users","Node · Express · Socket.IO · MongoDB",C)
