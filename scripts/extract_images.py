import re, os, base64
from pathlib import Path

root = Path(__file__).resolve().parent.parent
html_path = root / 'index.html'
out_dir = root / 'ridhanportfolio' / 'src' / 'assets'
out_dir.mkdir(parents=True, exist_ok=True)

html = html_path.read_text(encoding='utf-8')
pattern = re.compile(r'src="(data:(image/[^;]+);base64,([^"]+))"')

count = 0
for m in pattern.finditer(html):
    full_data = m.group(1)
    mime = m.group(2)  # e.g. image/jpeg
    b64 = m.group(3)
    subtype = mime.split('/')[-1]
    ext = 'jpg' if subtype in ('jpeg','jpg') else subtype
    count += 1
    out_name = f'image-{count}.{ext}'
    out_path = out_dir / out_name
    out_path.write_bytes(base64.b64decode(b64))
    print(f'WROTE: {out_path}')

if count == 0:
    print('No embedded images found.')
else:
    print(f'Total images extracted: {count}')
