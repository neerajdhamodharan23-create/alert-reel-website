"""Bundle index.html + styles.css + all referenced images into a single
self-contained design.html with inline CSS and base64 image data URIs."""
import base64
import re
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
os.chdir(ROOT)

MIME = {
    '.webp': 'image/webp',
    '.jpg':  'image/jpeg',
    '.jpeg': 'image/jpeg',
    '.png':  'image/png',
    '.svg':  'image/svg+xml',
    '.gif':  'image/gif',
}

def encode(path):
    if not os.path.exists(path):
        sys.stderr.write(f"  !! missing: {path}\n")
        return None
    ext = os.path.splitext(path)[1].lower()
    mime = MIME.get(ext, 'application/octet-stream')
    with open(path, 'rb') as f:
        return f'data:{mime};base64,' + base64.b64encode(f.read()).decode('ascii')

# ---- read source files ----
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()
with open('styles.css', 'r', encoding='utf-8') as f:
    css = f.read()

# ---- inline the stylesheet ----
html = html.replace(
    '<link rel="stylesheet" href="styles.css" />',
    f'<style>\n{css}\n</style>'
)

# ---- collect every image reference and encode once ----
img_re   = re.compile(r'(?P<attr>src|href)="(?P<path>[^"]+\.(?:webp|jpg|jpeg|png|gif|svg))"', re.I)
cache = {}
def repl(m):
    path = m.group('path')
    if path.startswith(('data:', 'http://', 'https://')):
        return m.group(0)
    if path not in cache:
        enc = encode(path)
        cache[path] = enc if enc else path
        if enc:
            print(f"  ok  {path}  ({os.path.getsize(path):,}b -> {len(enc):,} chars)")
    return f'{m.group("attr")}="{cache[path]}"'

print("Encoding images...")
html = img_re.sub(repl, html)

# ---- write output ----
out = 'design.html'
with open(out, 'w', encoding='utf-8') as f:
    f.write(html)

size = os.path.getsize(out)
print(f"\nWrote {out}  ({size:,}b = {size/1024/1024:.2f} MB)")
print(f"  CSS inlined: {len(css):,} chars")
print(f"  Images inlined: {len(cache)}")
