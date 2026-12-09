import sys
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"
steps = [("01", "PLAY", "missions in mixed reality"), ("02", "RECORD", "runs become demonstrations*"), ("03", "TRAIN", "robot policies learn from play")]
W, H, BW = 1000, 132, 270
xs = [0, (W - BW) / 2, W - BW]
o = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Play, record, train">
<defs>
 <linearGradient id="bx" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1b3d"/><stop offset="1" stop-color="#050b1f"/></linearGradient>
 <linearGradient id="ed" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#36d4ff" stop-opacity=".8"/><stop offset="1" stop-color="#2a5cff" stop-opacity=".3"/></linearGradient>
 <filter id="g" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>''']
for i, (n, t, sub) in enumerate(steps):
    x = xs[i]
    o.append(f'<g transform="translate({x} 10)"><rect x="1" y="1" width="{BW-2}" height="96" rx="16" fill="url(#bx)" stroke="url(#ed)" stroke-width="1.5"/>')
    o.append(f'<rect x="1" y="1" width="{BW-2}" height="96" rx="16" fill="none" stroke="#7fe8ff" stroke-width="2" opacity="0"><animate attributeName="opacity" values="0;.9;0;0" keyTimes="0;.08;.3;1" dur="4.5s" begin="{i*1.5}s" repeatCount="indefinite"/></rect>')
    o.append(f'<text x="24" y="42" font-family="{MONO}" font-size="15" fill="#36d4ff" letter-spacing="2">{n}</text>')
    o.append(f'<text x="58" y="44" font-family="{FONT}" font-size="26" font-weight="800" fill="#ffffff" letter-spacing="3">{t}</text>')
    o.append(f'<text x="24" y="74" font-family="{FONT}" font-size="15" fill="#9fb9d6">{sub}</text></g>')
for i in range(2):
    a = xs[i] + BW + 10; b = xs[i + 1] - 10; y = 59
    o.append(f'<line x1="{a}" y1="{y}" x2="{b-8}" y2="{y}" stroke="#2a5cff" stroke-opacity=".5" stroke-width="2" stroke-dasharray="4 6"><animate attributeName="stroke-dashoffset" values="20;0" dur="1s" repeatCount="indefinite"/></line>')
    o.append(f'<path d="M{b-10},{y-6} L{b},{y} L{b-10},{y+6}" fill="none" stroke="#36d4ff" stroke-width="2"/>')
    o.append(f'<circle r="4" cy="{y}" cx="{a}" opacity="0" fill="#bff6ff" filter="url(#g)"><animate attributeName="cx" values="{a};{b-4}" dur="1.5s" begin="{0.9+i*1.5}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.15;.85;1" dur="1.5s" begin="{0.9+i*1.5}s" repeatCount="indefinite"/></circle>')
o.append(f'<text x="{W/2}" y="{H-4}" text-anchor="middle" font-family="{FONT}" font-size="12.5" fill="#7d8da3">*Research builds record runs. The free public demo has recording turned off.</text>')
o.append('</svg>')
open(sys.argv[1], 'w').write('\n'.join(o))
