import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"assets")
SANS="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO="ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
ORANGE="#ff9900"; CYAN="#38bdf8"; GREEN="#3fb950"; PURPLE="#a78bfa"; TXT="#e6edf3"; MUTED="#8b949e"; SUB="#c9d1d9"
def esc(s): return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
def w(s,fs,k=0.6): return len(s)*fs*k
def save(name,svg):
    open(os.path.join(OUT,name),"w").write(svg)

BASE_STYLE="""
.fade{animation:f .9s ease-out both}@keyframes f{0%{opacity:0;transform:translateY(8px)}100%{opacity:1;transform:none}}
.dot{animation:p 1.6s ease-in-out infinite}@keyframes p{0%,100%{opacity:1}50%{opacity:.25}}
.flow{stroke-dasharray:6 8;animation:fl 1.2s linear infinite}@keyframes fl{to{stroke-dashoffset:-28}}
"""
REDUCE="@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
BG_DEFS="""<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0a0f1a"/><stop offset=".6" stop-color="#0b1626"/><stop offset="1" stop-color="#0f2742"/></linearGradient>
<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#38bdf8" stroke-opacity=".05"/></pattern>
<linearGradient id="edge" x1="0" x2="1"><stop offset="0" stop-color="#ff9900"/><stop offset=".5" stop-color="#38bdf8"/><stop offset="1" stop-color="#a78bfa"/></linearGradient>"""
def frame(W,H): return f'<rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/><rect width="{W}" height="{H}" rx="18" fill="url(#grid)"/><rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="18" fill="none" stroke="url(#edge)" stroke-opacity=".55"/>'

# ---------- 1. HERO ----------
W,H=1200,320
nodes=[("COMMIT","git push"),("BUILD","GitHub Actions"),("SCAN","SAST · Trivy"),("DEPLOY","Argo CD → EKS"),("OBSERVE","Prometheus · Grafana")]
xs=[110+i*245 for i in range(5)]; y=250
pipe=f'<path d="M{xs[0]} {y}H{xs[-1]}" stroke="#1f3a5a" stroke-width="3"/><path class="flow" d="M{xs[0]} {y}H{xs[-1]}" stroke="url(#edge)" stroke-width="3" fill="none"/>'
for i in range(3):
    pipe+=f'<circle r="5" fill="{ORANGE}"><animateMotion dur="4s" begin="{i*1.33:.2f}s" repeatCount="indefinite" path="M{xs[0]} {y}H{xs[-1]}"/><animate attributeName="opacity" values="0;1;1;0" dur="4s" begin="{i*1.33:.2f}s" repeatCount="indefinite"/></circle>'
cols=[GREEN,CYAN,PURPLE,ORANGE,GREEN]
for i,(a,b) in enumerate(nodes):
    x=xs[i]; c=cols[i]
    pipe+=f'<circle cx="{x}" cy="{y}" r="14" fill="#0a0f1a" stroke="{c}" stroke-width="2"/><circle class="dot" cx="{x}" cy="{y}" r="5" fill="{c}" style="animation-delay:{i*.3}s"/>'
    pipe+=f'<text x="{x}" y="{y-26}" text-anchor="middle" font-family="{MONO}" font-size="12" font-weight="700" letter-spacing="1.5" fill="{c}">{a}</text>'
    pipe+=f'<text x="{x}" y="{y+34}" text-anchor="middle" font-family="{SANS}" font-size="12" fill="{MUTED}">{esc(b)}</text>'
pods=""
for r in range(3):
    for c in range(5):
        k=r*5+c
        col=GREEN if k not in (7,) else ORANGE
        pods+=f'<rect class="dot" x="{968+c*36}" y="{96+r*30}" width="26" height="20" rx="4" fill="{col}" fill-opacity=".18" stroke="{col}" stroke-opacity=".7" style="animation-delay:{(k*0.17)%1.6:.2f}s"/>'
hero=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Mohammad Jasim. DevOps and Cloud Engineer: AWS, Kubernetes, Terraform, CI/CD and DevSecOps.">
<style>{BASE_STYLE}
.scan{{animation:s 6s linear infinite}}@keyframes s{{0%{{transform:translateX(-240px)}}100%{{transform:translateX(1200px)}}}}
{REDUCE}</style>
<defs>{BG_DEFS}<linearGradient id="beam" x1="0" x2="1"><stop offset="0" stop-color="#38bdf8" stop-opacity="0"/><stop offset=".5" stop-color="#38bdf8" stop-opacity=".10"/><stop offset="1" stop-color="#38bdf8" stop-opacity="0"/></linearGradient><clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>
<g clip-path="url(#c)">{frame(W,H)}<rect class="scan" width="240" height="{H}" fill="url(#beam)"/></g>
<g class="fade">
<rect x="56" y="36" width="250" height="30" rx="15" fill="{GREEN}" fill-opacity=".12" stroke="{GREEN}" stroke-opacity=".5"/>
<circle class="dot" cx="76" cy="51" r="5" fill="{GREEN}"/>
<text x="90" y="56" font-family="{MONO}" font-size="12" font-weight="700" fill="{GREEN}" letter-spacing="1.5">ALL SYSTEMS OPERATIONAL</text>
<text x="54" y="128" font-family="{SANS}" font-size="64" font-weight="800" fill="#fff" letter-spacing="-1.5">Mohammad Jasim</text>
<text x="58" y="166" font-family="{SANS}" font-size="22" font-weight="500" fill="{SUB}">DevOps &amp; Cloud Engineer <tspan fill="{ORANGE}">·</tspan> AWS <tspan fill="{ORANGE}">·</tspan> Kubernetes <tspan fill="{ORANGE}">·</tspan> Terraform <tspan fill="{ORANGE}">·</tspan> DevSecOps</text>
<text x="1144" y="56" text-anchor="end" font-family="{MONO}" font-size="12" fill="{MUTED}">cluster: <tspan fill="{CYAN}">eks-prod</tspan> · pods <tspan fill="{GREEN}">Ready</tspan></text>
{pods}
</g>
<g class="fade" style="animation-delay:.3s">{pipe}</g>
</svg>'''
save("hero.svg",hero)

# ---------- 2. OPEN TO WORK ----------
W,H=1200,176
chips=[("AWS · Amazon EKS","#2d1f0b","#bb8009","#f2cc60"),("Terraform · Ansible","#251a3d","#8957e5","#d2a8ff"),("GitHub Actions CI/CD","#0c2240","#1f6feb","#79c0ff"),("DevSecOps","#0f2a17","#238636","#7ee787"),("Prometheus · Grafana","#2a1215","#da3633","#ffa198")]
cx=40; ch=""
for t,bg,st,fg in chips:
    cw=w(t,14,0.6)+32
    ch+=f'<rect x="{cx}" y="118" width="{cw:.0f}" height="32" rx="16" fill="{bg}" stroke="{st}"/><text x="{cx+cw/2:.0f}" y="139" text-anchor="middle" fill="{fg}">{esc(t)}</text>'
    cx+=cw+10
gear=""
for i in range(8):
    gear+=f'<rect x="-6" y="-42" width="12" height="16" rx="2" transform="rotate({i*45})"/>'
otw=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Open to work: DevOps, Cloud, SRE and Platform Engineer roles. Remote or Chennai, India. mojasim.tech@gmail.com">
<style>.f{{font-family:{SANS}}}
.ring{{transform-box:fill-box;transform-origin:center;animation:ring 1.8s ease-out infinite}}@keyframes ring{{0%{{opacity:.7;transform:scale(1)}}100%{{opacity:0;transform:scale(2.6)}}}}
.spin{{animation:sp 8s linear infinite}}@keyframes sp{{to{{transform:rotate(360deg)}}}}
.glow{{animation:g 3s ease-in-out infinite}}@keyframes g{{0%,100%{{opacity:.3}}50%{{opacity:.9}}}}
{REDUCE}</style>
<defs><linearGradient id="edge" x1="0" x2="1"><stop offset="0" stop-color="#ff9900"/><stop offset=".5" stop-color="#38bdf8"/><stop offset="1" stop-color="#a78bfa"/></linearGradient></defs>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="#0a0f1a" stroke="url(#edge)" stroke-width="2"/>
<rect class="glow" x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="none" stroke="url(#edge)"/>
<circle class="ring" cx="50" cy="44" r="8" fill="{GREEN}"/><circle cx="50" cy="44" r="8" fill="{GREEN}"/>
<text class="f" x="70" y="50" font-size="16" font-weight="800" letter-spacing="2.5" fill="{GREEN}">OPEN TO WORK</text>
<text class="f" x="236" y="50" font-size="15" fill="{MUTED}">· remote or Chennai, India · immediate joiner</text>
<text class="f" x="40" y="96" font-size="34" font-weight="800" fill="{TXT}">DevOps · Cloud · SRE · Platform Engineer</text>
<g class="f" font-size="14" font-weight="600">{ch}</g>
<g transform="translate(1085 74)"><g class="spin" fill="{ORANGE}" fill-opacity=".85">{gear}<circle r="30" fill="none" stroke="{ORANGE}" stroke-width="10"/></g><circle r="11" fill="{CYAN}"/></g>
<text class="f" x="1085" y="150" text-anchor="middle" font-size="14" fill="{MUTED}">mojasim.tech@gmail.com</text>
</svg>'''
save("open-to-work.svg",otw)

# ---------- 3. IMPACT ----------
W,H=1200,404
cards=[
 (ORANGE,"AI OPS AGENT","Production issue detection with AI",
  ["Built an Amazon Bedrock agent with MCP servers","that reads Kubernetes pod, worker node and","CI/CD logs and flags failures with likely causes."],["Amazon Bedrock","MCP","Python"]),
 (CYAN,"ZERO-DOWNTIME UPGRADE","Amazon EKS 1.30 → 1.32",
  ["Upgraded the control plane and node groups","step by step with rolling node replacement,","keeping live workloads serving traffic."],["Amazon EKS","Helm","kubectl"]),
 (GREEN,"DEVSECOPS","Security gates in every pipeline",
  ["Added SAST, dependency, secret and Trivy","image scans to GitHub Actions, plus custom Git","hooks that block unauthorized code changes."],["GitHub Actions","Trivy","Git hooks"]),
 (PURPLE,"FINOPS","AWS cost optimization",
  ["Right-sized and cleaned up EC2, Kubernetes,","S3, RDS and Lambda usage, and added","CloudWatch monitoring with a CloudFront CDN."],["EC2","S3 · RDS","CloudWatch"]),
]
cw,chh=552,132; body=""
for i,(c,tag,title,lines,tags) in enumerate(cards):
    x=40+(i%2)*(cw+16); yy=100+(i//2)*(chh+18)
    g=f'<g class="fade" style="animation-delay:{.15*i:.2f}s"><rect x="{x}" y="{yy}" width="{cw}" height="{chh}" rx="12" fill="#0d1726" stroke="{c}" stroke-opacity=".35"/>'
    g+=f'<rect x="{x}" y="{yy}" width="4" height="{chh}" rx="2" fill="{c}"/>'
    g+=f'<circle class="dot" cx="{x+24}" cy="{yy+26}" r="4" fill="{c}" style="animation-delay:{.4*i}s"/><text x="{x+36}" y="{yy+30}" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="1.5" fill="{c}">{tag}</text>'
    g+=f'<text x="{x+20}" y="{yy+56}" font-family="{SANS}" font-size="18" font-weight="700" fill="{TXT}">{esc(title)}</text>'
    for j,l in enumerate(lines):
        g+=f'<text x="{x+20}" y="{yy+80+j*19}" font-family="{SANS}" font-size="13.5" fill="{MUTED}">{esc(l)}</text>'
    tx=x+cw-16
    for t in reversed(tags):
        tw=w(t,10.5,0.62)+16; tx-=tw
        g+=f'<rect x="{tx:.0f}" y="{yy+16}" width="{tw:.0f}" height="20" rx="10" fill="{c}" fill-opacity=".1" stroke="{c}" stroke-opacity=".45"/><text x="{tx+tw/2:.0f}" y="{yy+30}" text-anchor="middle" font-family="{MONO}" font-size="10.5" fill="{c}">{esc(t)}</text>'
        tx-=6
    body+=g+'</g>'
impact=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="What I've built and run in production: Bedrock AI ops agent, zero-downtime EKS upgrade, DevSecOps pipelines, AWS cost optimization.">
<style>{BASE_STYLE}{REDUCE}</style><defs>{BG_DEFS}</defs>{frame(W,H)}
<text x="40" y="58" font-family="{SANS}" font-size="26" font-weight="800" fill="#fff">What I've built &amp; run in production</text>
<text x="1160" y="58" text-anchor="end" font-family="{MONO}" font-size="12" fill="{MUTED}">$ kubectl get <tspan fill="{CYAN}">achievements</tspan> -o wide</text>
<path class="flow" d="M40 76H1160" stroke="url(#edge)" stroke-opacity=".5"/>
{body}</svg>'''
save("impact.svg",impact)

# ---------- 4. PIPELINE / ARCHITECTURE ----------
W,H=1200,420
bw,bh=230,70
row1=[(40,"Developer","git push · trunk-based",MUTED),(343,"GitHub Actions","build · test · Docker",CYAN),(646,"Security gate","SAST · deps · secrets · Trivy",GREEN),(930,"Amazon ECR","versioned images",ORANGE)]
row2=[(930,"Amazon EKS","Argo CD · Helm · rolling",ORANGE),(646,"Observability","Prometheus · Grafana · Loki",CYAN),(343,"AI Ops Agent","Bedrock + MCP reads logs",PURPLE),(40,"Alert","likely root cause → team",GREEN)]
y1,y2=96,206
def box(x,y,t,s,c,d):
    return (f'<g class="fade" style="animation-delay:{d:.2f}s"><rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="10" fill="#0d1726" stroke="{c}" stroke-opacity=".6"/>'
            f'<text x="{x+bw/2}" y="{y+30}" text-anchor="middle" font-family="{SANS}" font-size="16" font-weight="700" fill="{TXT}">{esc(t)}</text>'
            f'<text x="{x+bw/2}" y="{y+52}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{c}">{esc(s)}</text></g>')
bx=""
for i,(x,t,s,c) in enumerate(row1): bx+=box(x,y1,t,s,c,.1*i)
for i,(x,t,s,c) in enumerate(row2): bx+=box(x,y2,t,s,c,.4+.1*i)
cy1,cy2=y1+bh/2,y2+bh/2
path=f"M{40+bw/2} {cy1}H{930+bw/2}V{cy2}H{40+bw/2}"
lines=f'<path d="{path}" fill="none" stroke="#1f3a5a" stroke-width="2"/><path class="flow" d="{path}" fill="none" stroke="url(#edge)" stroke-width="2"/>'
pk=""
for i in range(4):
    pk+=f'<circle r="5" fill="{ORANGE}"><animateMotion dur="7s" begin="{i*1.75}s" repeatCount="indefinite" path="{path}"/></circle>'
# feedback loop agent -> EKS (dashed arc below)
loop=f'<path d="M{343+bw/2} {y2+bh}C{343+bw/2} {y2+bh+40} {930+bw/2} {y2+bh+40} {930+bw/2} {y2+bh}" fill="none" stroke="{PURPLE}" stroke-opacity=".7" stroke-width="1.5" stroke-dasharray="4 5" class="flow"/><text x="{(343+930+bw)/2}" y="{y2+bh+50}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{PURPLE}">watches pods · nodes · pipelines</text>'
tf=f'''<g class="fade" style="animation-delay:.9s"><rect x="40" y="348" width="1120" height="44" rx="10" fill="{PURPLE}" fill-opacity=".08" stroke="{PURPLE}" stroke-opacity=".5"/>
<text x="60" y="375" font-family="{MONO}" font-size="12" font-weight="700" fill="{PURPLE}" letter-spacing="1">TERRAFORM MODULES</text>
<text x="230" y="375" font-family="{SANS}" font-size="13" fill="{SUB}">VPC · EKS · RDS · ECR · S3 · Route 53 · CloudFront · IAM, provisioned from reusable modules through CI</text></g>'''
pipe=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="How I ship: git push, GitHub Actions, security scans, Amazon ECR, Argo CD to Amazon EKS, observability, and an AI ops agent, on Terraform-provisioned AWS.">
<style>{BASE_STYLE}{REDUCE}</style><defs>{BG_DEFS}</defs>{frame(W,H)}
<text x="40" y="58" font-family="{SANS}" font-size="26" font-weight="800" fill="#fff">How I ship to production</text>
<text x="1160" y="58" text-anchor="end" font-family="{MONO}" font-size="12" fill="{MUTED}">commit <tspan fill="{ORANGE}">→</tspan> scan <tspan fill="{ORANGE}">→</tspan> deploy <tspan fill="{ORANGE}">→</tspan> observe <tspan fill="{ORANGE}">→</tspan> heal</text>
{lines}{pk}{bx}{loop}{tf}</svg>'''
save("pipeline.svg",pipe)

# ---------- 5. PROJECTS ----------
W,H=1200,330
projs=[
 (ORANGE,"Pizza-App","Microservices on Amazon EKS",["Kafka and Redis services deployed with Helm on EKS","Infrastructure from reusable Terraform modules","GitHub Actions CI/CD with SAST and Trivy gates","Infracost cost checks on Terraform changes"],["EKS","Kafka","Redis","Terraform"],"github.com/mo-jasim/Pizza-Store-Deployment"),
 (CYAN,"Healthcare Platform","Containerized app on AWS",["Docker images pushed to Amazon ECR, run on EKS","Dependency, secret and image scans in the pipeline","CloudWatch monitoring and a CloudFront CDN","Right-sized resources to keep AWS cost low"],["Docker","ECR","CloudWatch","DevSecOps"],"github.com/mo-jasim/Health-Care-Plateform"),
]
body=""
for i,(c,name,sub,bul,tags,link) in enumerate(projs):
    x=40+i*568; y=92; cw=552; ch=210
    g=f'<g class="fade" style="animation-delay:{.2*i}s"><rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="12" fill="#0d1726" stroke="{c}" stroke-opacity=".4"/>'
    g+=f'<rect x="{x}" y="{y}" width="{cw}" height="4" rx="2" fill="{c}"/>'
    g+=f'<text x="{x+22}" y="{y+40}" font-family="{SANS}" font-size="21" font-weight="800" fill="{TXT}">{esc(name)}</text>'
    g+=f'<text x="{x+22+w(name,21,0.56)+12:.0f}" y="{y+40}" font-family="{SANS}" font-size="14" fill="{c}">{esc(sub)}</text>'
    for j,b in enumerate(bul):
        g+=f'<text x="{x+22}" y="{y+70+j*22}" font-family="{SANS}" font-size="13.5" fill="{SUB}"><tspan fill="{c}">▸ </tspan>{esc(b)}</text>'
    tx=x+22
    for t in tags:
        tw=w(t,10.5,0.62)+16
        g+=f'<rect x="{tx:.0f}" y="{y+168}" width="{tw:.0f}" height="20" rx="10" fill="{c}" fill-opacity=".1" stroke="{c}" stroke-opacity=".45"/><text x="{tx+tw/2:.0f}" y="{y+182}" text-anchor="middle" font-family="{MONO}" font-size="10.5" fill="{c}">{t}</text>'
        tx+=tw+6
    body+=g+'</g>'
proj=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Featured projects: Pizza-App microservices on Amazon EKS, and Healthcare Platform on AWS.">
<style>{BASE_STYLE}{REDUCE}</style><defs>{BG_DEFS}</defs>{frame(W,H)}
<text x="40" y="58" font-family="{SANS}" font-size="26" font-weight="800" fill="#fff">Featured projects</text>
<text x="1160" y="58" text-anchor="end" font-family="{MONO}" font-size="12" fill="{MUTED}">$ terraform apply <tspan fill="{GREEN}">✓ complete</tspan></text>
{body}</svg>'''
save("projects.svg",proj)

# ---------- 6. STACK ----------
groups=[
 ("CLOUD · AWS",ORANGE,["EC2","EKS","ECS","ECR","RDS","S3","Lambda","Route 53","CloudFront","CloudWatch","IAM","Bedrock"]),
 ("CONTAINERS",CYAN,["Docker","Kubernetes","Helm","Argo CD"]),
 ("IaC & CONFIG",PURPLE,["Terraform","Ansible"]),
 ("CI/CD",CYAN,["GitHub Actions","AWS CodePipeline","Git"]),
 ("SECURITY",GREEN,["Trivy","SAST","Dependency scans","Secret scans"]),
 ("OBSERVABILITY",ORANGE,["Prometheus","Grafana","Loki","CloudWatch"]),
 ("LINUX & SCRIPTING",GREEN,["Ubuntu","CentOS","Bash","Python","Nginx","PostgreSQL"]),
]
W=1200; y=96; body=""; k=0
for gi,(label,c,items) in enumerate(groups):
    g=f'<g class="fade" style="animation-delay:{.1*gi:.2f}s"><circle class="dot" cx="48" cy="{y+13}" r="4" fill="{c}" style="animation-delay:{.25*gi}s"/><text x="62" y="{y+18}" font-family="{MONO}" font-size="12" font-weight="700" letter-spacing="1.2" fill="{c}">{esc(label)}</text>'
    x=250
    for it in items:
        tw=w(it,12.5,0.58)+26
        if x+tw>1160: x=250; y+=36
        g+=f'<rect x="{x:.0f}" y="{y}" width="{tw:.0f}" height="26" rx="13" fill="{c}" fill-opacity=".09" stroke="{c}" stroke-opacity=".5"/><text x="{x+tw/2:.0f}" y="{y+17.5}" text-anchor="middle" font-family="{SANS}" font-size="12.5" font-weight="600" fill="{TXT}">{esc(it)}</text>'
        x+=tw+8
    body+=g+'</g>'; y+=42
H=y+20
stack=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Tech stack: AWS, Docker, Kubernetes, Helm, Argo CD, Terraform, Ansible, GitHub Actions, Trivy, Prometheus, Grafana, Loki, Linux, Bash, Python.">
<style>{BASE_STYLE}{REDUCE}</style><defs>{BG_DEFS}</defs>{frame(W,H)}
<text x="40" y="58" font-family="{SANS}" font-size="26" font-weight="800" fill="#fff">Toolbelt</text>
<text x="1160" y="58" text-anchor="end" font-family="{MONO}" font-size="12" fill="{MUTED}">$ helm list <tspan fill="{GREEN}">--all-namespaces</tspan></text>
<path class="flow" d="M40 76H1160" stroke="url(#edge)" stroke-opacity=".5"/>
{body}</svg>'''
save("stack.svg",stack)
print("ok")
