import base64, io, sys
from PIL import Image
import numpy as np
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
bg = im.resize((2000, 600), Image.LANCZOS)
buf = io.BytesIO(); bg.save(buf, "JPEG", quality=84, optimize=True, progressive=True)
bg64 = base64.b64encode(buf.getvalue()).decode()
a = np.array(im.resize((1500, 450), Image.LANCZOS)).astype(float)
mn = a.min(axis=2)
mask = np.clip((mn - 60) / 150, 0, 1); mask[:, 950:] = 0
mimg = Image.fromarray((mask * 255).astype("uint8"), "L")
buf = io.BytesIO(); mimg.save(buf, "PNG", optimize=True)
m64 = base64.b64encode(buf.getvalue()).decode()

strings = [((1067.5,111.5),(1096,227.5)),((1105,136),(1122.5,217.5)),((1156.5,146),(1160,192.5)),
           ((1216.5,146),(1204,232.5)),((1267.5,126.5),(1241,255))]
pulses = []
for i, ((x1,y1),(x2,y2)) in enumerate(strings):
    for k in range(2):
        d = 2.4; begin = f"{i*0.37 + k*1.2:.2f}s"
        pulses.append(f'''<circle r="5.5" fill="url(#pulse)" filter="url(#glow)" opacity="0">
  <animateMotion dur="{d}s" begin="{begin}" repeatCount="indefinite" path="M{x1},{y1} L{x2},{y2}" keyPoints="0;1" keyTimes="0;1" calcMode="spline" keySplines=".4 0 .6 1"/>
  <animate attributeName="opacity" dur="{d}s" begin="{begin}" repeatCount="indefinite" values="0;1;1;0" keyTimes="0;.1;.8;1"/>
</circle>''')
    pulses.append(f'''<circle cx="{x1}" cy="{y1}" r="9" fill="#7fe8ff" filter="url(#glow)" opacity=".0">
  <animate attributeName="opacity" values="0;.55;0" dur="2.4s" begin="{i*0.37:.2f}s" repeatCount="indefinite"/>
  <animate attributeName="r" values="5;12;5" dur="2.4s" begin="{i*0.37:.2f}s" repeatCount="indefinite"/></circle>''')
    pulses.append(f'''<circle cx="{x2}" cy="{y2}" r="6" fill="#7fe8ff" filter="url(#glow)" opacity="0">
  <animate attributeName="opacity" values="0;0;.7;0" keyTimes="0;.75;.88;1" dur="2.4s" begin="{i*0.37:.2f}s" repeatCount="indefinite"/></circle>''')

rng = np.random.default_rng(7)
parts = []
for j in range(26):
    x = rng.uniform(20, 1480); y = rng.uniform(20, 440); r = rng.uniform(.8, 2.0)
    dur = rng.uniform(6, 12); dy = rng.uniform(25, 60); b = rng.uniform(0, 8)
    parts.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#9be9ff" opacity="0"><animate attributeName="opacity" values="0;.7;0" dur="{dur:.1f}s" begin="{b:.1f}s" repeatCount="indefinite"/><animateTransform attributeName="transform" type="translate" values="0 0;0 -{dy:.0f}" dur="{dur:.1f}s" begin="{b:.1f}s" repeatCount="indefinite"/></circle>')

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1500 450" width="1500" height="450" role="img" aria-label="RoboTrainerXR: teach robots with your hands">
<title>RoboTrainerXR</title>
<defs>
  <clipPath id="frame"><rect width="1500" height="450" rx="22"/></clipPath>
  <radialGradient id="pulse"><stop offset="0" stop-color="#fff"/><stop offset=".45" stop-color="#8ff0ff"/><stop offset="1" stop-color="#18c8ff" stop-opacity="0"/></radialGradient>
  <filter id="glow" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="3.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <linearGradient id="sheen" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#5fe3ff" stop-opacity="0"/><stop offset=".5" stop-color="#bff6ff" stop-opacity=".95"/><stop offset="1" stop-color="#5fe3ff" stop-opacity="0"/></linearGradient>
  <mask id="wm" maskUnits="userSpaceOnUse" x="0" y="0" width="1500" height="450"><image width="1500" height="450" xlink:href="data:image/png;base64,{m64}"/></mask>
  <pattern id="grid" width="36" height="36" patternUnits="userSpaceOnUse"><path d="M36 0H0V36" fill="none" stroke="#3aa8ff" stroke-opacity=".10" stroke-width="1"/></pattern>
  <linearGradient id="gridfade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset=".6" stop-color="#fff" stop-opacity=".15"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <mask id="gm"><rect width="1500" height="450" fill="url(#gridfade)"/></mask>
  <linearGradient id="scan" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4fd8ff" stop-opacity="0"/><stop offset="1" stop-color="#4fd8ff" stop-opacity=".16"/></linearGradient>
  <linearGradient id="ul" x1="0" x2="1"><stop offset="0" stop-color="#29c9ff"/><stop offset="1" stop-color="#2b6bff" stop-opacity="0"/></linearGradient>
  <clipPath id="type"><rect x="80" y="262" width="0" height="60"><animate attributeName="width" values="0;760;760" keyTimes="0;.28;1" dur="9s" begin=".6s" fill="freeze" calcMode="spline" keySplines=".3 0 .4 1;0 0 1 1"/></rect></clipPath>
</defs>
<g clip-path="url(#frame)">
  <image width="1500" height="450" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/jpeg;base64,{bg64}"/>
  <rect width="1500" height="450" fill="url(#grid)" mask="url(#gm)"><animate attributeName="opacity" values=".5;1;.5" dur="6s" repeatCount="indefinite"/></rect>
  <rect x="0" y="-120" width="1500" height="120" fill="url(#scan)"><animate attributeName="y" values="-120;450" dur="5.5s" repeatCount="indefinite"/></rect>
  <g mask="url(#wm)"><rect x="-300" y="160" width="260" height="110" fill="url(#sheen)" transform="skewX(-20)"><animate attributeName="x" values="-300;-300;1150" keyTimes="0;.55;1" dur="5s" repeatCount="indefinite"/></rect></g>
  {''.join(parts)}
  {''.join(pulses)}
  <g clip-path="url(#type)">
    <text x="84" y="304" font-family="{FONT}" font-size="34" font-weight="600" fill="#eaf6ff" letter-spacing=".5">Teach robots with your hands.</text>
  </g>
  <rect x="86" y="318" width="0" height="3" rx="1.5" fill="url(#ul)"><animate attributeName="width" values="0;0;300" keyTimes="0;.4;1" dur="2.6s" begin=".6s" fill="freeze"/></rect>
  <g opacity="0" font-family="{MONO}" font-size="16" letter-spacing="3" fill="#7fdcff">
    <animate attributeName="opacity" values="0;1" dur="1s" begin="2.4s" fill="freeze"/>
    <text x="86" y="356">MIXED-REALITY GAME · META QUEST · OPEN ROBOT DATA</text>
    <rect x="710" y="342" width="10" height="17" fill="#7fdcff"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" repeatCount="indefinite"/></rect>
  </g>
</g>
<rect x=".5" y=".5" width="1499" height="449" rx="22" fill="none" stroke="#2a8cff" stroke-opacity=".35"/>
</svg>'''
open(out, "w").write(svg)
print(len(svg)//1024, "KB")
