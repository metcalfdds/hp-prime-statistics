import re, io, sys, subprocess
s = io.open(sys.argv[1], encoding='utf-8').read()
s = re.sub(r'data:[a-z/+.-]+;base64,[A-Za-z0-9+/=]+', 'DATA', s)
urls = sorted(set(re.findall(r'href="(https?://[^"]+)"', s)))
for u in urls:
    r = subprocess.run(['curl', '-s', '-o', '/dev/null', '-L', '--max-time', '25', '-A', 'Mozilla/5.0', '-w', '%{http_code} %{url_effective}', u.split('#')[0]], capture_output=True, text=True)
    print(r.stdout.strip()[:120], ' <- ', u)
