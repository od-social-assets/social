"""End card: design-kit/templates/carousel/07-close.svg adapted to 1080x1920. Usage: python3 -I endcard.py <out dir>"""
import os, re, sys, subprocess
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, '..', '..'); O = sys.argv[1]
s = open(os.path.join(R, 'design-kit/templates/carousel/07-close.svg')).read()
def sub(a, b, n=1):
    global s; assert a in s, a[:60]; s = s.replace(a, b) if n == 0 else s.replace(a, b, n)
sub('width="1080" height="1350" viewBox="0 0 1080 1350"', 'width="1080" height="1920" viewBox="0 0 1080 1920"')
sub('width="1080" height="1350"', 'width="1080" height="1920"', 0)
sub('<title>Who will you find first?</title>', '<title>Start with your structure.</title>')
for a, b in (('cy="297.0"', 'cy="422.4"'), ('ry="607.5"', 'ry="864"'), ('cy="594.0"', 'cy="844.8"'), ('ry="567.0"', 'ry="806.4"'), ('cy="432.0"', 'cy="614.4"'), ('ry="472.49999999999994"', 'ry="672"'), ('scale(0.75 1.2272727272727273)', 'scale(0.75 1.7454545454545454)'), ('<svg x="72" y="66" width="260" height="38.8160435594669"', '<svg x="72" y="110" width="300" height="44.79"')): sub(a, b)
i = s.index('<text x="72" y="211"'); head = s[:i]
T = lambda x, y, sz, w, c, t, ls=0, a='start': f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Roboto, Arial, sans-serif" font-size="{sz}" font-weight="{w}" letter-spacing="{ls}" fill="{c}">{t}</text>'
import base64, io
from PIL import Image
im = Image.open(os.path.join(R, 'shots/employee-directory-business-units.webp')).convert('RGB'); b = io.BytesIO(); im.save(b, 'PNG')
body = (T(68, 440, 136, 700, '#1E222D', 'Start with', -6.8) + T(68, 587, 136, 700, '#6B7280', 'your structure.', -6.8)
        + T(72, 700, 44, 600, '#1E222D', 'Employee directory software for Microsoft 365')
        + '<rect x="72" y="768" width="330" height="96" rx="48" fill="#323846"/>' + T(237, 829, 42, 700, '#FFFFFF', 'Try it free', 0, 'middle') + T(440, 830, 44, 600, '#1E222D', 'onedirectory.com')
        + '<rect x="48" y="960" width="984" height="650" rx="32" fill="#EEF0F3"/><rect x="50" y="962" width="980" height="646" rx="30" fill="#F6F7F9"/>'
        + f'<image x="72" y="984" width="936" height="602" preserveAspectRatio="xMidYMid meet" xlink:href="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}"/></svg>')
open(O + '/end.svg', 'w').write(head + body); subprocess.run(['rsvg-convert', O + '/end.svg', '-o', O + '/end.png'], check=True)
