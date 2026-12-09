import sys
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"
cards = [("113", "ROBOT TASKS"), ("2,795", "OPEN VR DEMOS"), ("6", "TASK SUITES"), ("FREE", "QUEST DEMO")]
W, H, CW, GAP = 1000, 168, 235, 20
H_D, FS, ADV = 64, 56, 35
out = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="113 robot tasks, 2,795 open VR demonstrations, 6 task suites, free Quest demo">
<defs>
 <linearGradient id="card" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1b3d"/><stop offset="1" stop-color="#050b1f"/></linearGradient>
 <linearGradient id="edge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#36d4ff" stop-opacity=".85"/><stop offset=".5" stop-color="#2a5cff" stop-opacity=".25"/><stop offset="1" stop-color="#36d4ff" stop-opacity=".6"/></linearGradient>
 <linearGradient id="num" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#8fe6ff"/></linearGradient>
 <linearGradient id="run" x1="0" x2="1"><stop offset="0" stop-color="#5fe3ff" stop-opacity="0"/><stop offset=".5" stop-color="#bdf5ff"/><stop offset="1" stop-color="#5fe3ff" stop-opacity="0"/></linearGradient>
 <filter id="g" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>''']
for ci, (val, label) in enumerate(cards):
    x0 = ci * (CW + GAP); delay = 0.25 + ci * 0.22
    out.append(f'<g transform="translate({x0} 0)">')
    out.append(f'<rect x="1" y="1" width="{CW-2}" height="{H-2}" rx="18" fill="url(#card)" stroke="url(#edge)" stroke-width="1.5"/>')
    out.append(f'<clipPath id="top{ci}"><rect x="18" y="0" width="{CW-36}" height="4"/></clipPath>')
    out.append(f'<rect x="-120" y="0.5" width="120" height="2.5" fill="url(#run)" clip-path="url(#top{ci})"><animate attributeName="x" values="-120;{CW}" dur="3.2s" begin="{ci*0.8:.1f}s" repeatCount="indefinite"/></rect>')
    n = len(val); total = sum(ADV * (0.45 if c == ',' else 1) for c in val)
    x = (CW - total) / 2; base_y = 92
    out.append(f'<g filter="url(#g)">')
    if val.isalpha():
        out.append(f'<text x="{CW/2}" y="{base_y}" text-anchor="middle" font-family="{FONT}" font-size="{FS}" font-weight="800" fill="url(#num)" letter-spacing="2" opacity="0"><animate attributeName="opacity" values="0;1" dur=".8s" begin="{delay+.6:.2f}s" fill="freeze"/>{val}</text>')
        out.append(f'<text x="{CW/2}" y="{base_y}" text-anchor="middle" font-family="{FONT}" font-size="{FS}" font-weight="800" fill="url(#num)" letter-spacing="2"><animate attributeName="opacity" values="1;0" dur=".01s" begin="0s" fill="freeze"/>{val}</text>')
    else:
        for di, c in enumerate(val):
            if c == ',':
                out.append(f'<text x="{x+ADV*0.22:.1f}" y="{base_y}" text-anchor="middle" font-family="{FONT}" font-size="{FS}" font-weight="800" fill="url(#num)">,</text>')
                x += ADV * 0.45; continue
            d = int(c); cx = x + ADV / 2
            out.append(f'<clipPath id="c{ci}_{di}"><rect x="{x-4:.1f}" y="{base_y-47}" width="{ADV+8}" height="58"/></clipPath>')
            strip = ''.join(f'<text x="{cx:.1f}" y="{base_y + k*H_D}" text-anchor="middle" font-family="{FONT}" font-size="{FS}" font-weight="800" fill="url(#num)">{(d + k) % 10}</text>' for k in range(21))
            dur = 1.4 + 0.25 * (n - di)
            out.append(f'<g clip-path="url(#c{ci}_{di})"><g>{strip}<animateTransform attributeName="transform" type="translate" values="0 {-20*H_D};0 0" dur="{dur:.2f}s" begin="{delay:.2f}s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".15 .7 .25 1"/></g></g>')
            x += ADV
    out.append('</g>')
    out.append(f'<text x="{CW/2}" y="132" text-anchor="middle" font-family="{MONO}" font-size="14" letter-spacing="3" fill="#7fb8d9">{label}</text>')
    out.append('</g>')
out.append('</svg>')
open(sys.argv[1], 'w').write('\n'.join(out))
