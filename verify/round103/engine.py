"""Rebuild a Lab web page on the approved heading plan.

H1  chapter title ("Name: subtitle")
H2  What it does / When you would use it / What goes in / What comes out /
    What the results mean / Try this / Background / On the HP Prime / References
H3  only inside an H2: each tool under Try this, each panel under Background.
Headings inside a tool become <p class="subhead"> captions, so no H4 is needed.
Every tool keeps its markup, ids and script; only headings move or change level.
"""
import re, html as H

CSS = """
/* Heading plan, 21 Dec 2026 */
.guide .wrap{max-width:860px}
.guide h2{font-size:clamp(22px,2.6vw,28px);margin:26px 0 8px}
.guide h2:first-child{margin-top:0}
.guide p,.guide li{font-size:17px;max-width:72ch}
.guide ul{padding-left:1.3em;margin:0 0 10px}
.tryhead{max-width:72ch;margin-bottom:18px}
.tryhead h2{margin-bottom:8px}
.toolhead{max-width:76ch;margin:0 0 14px}
.toolhead h3{font-size:clamp(21px,2.4vw,26px);margin:0 0 8px}
ol.steps{margin:0 0 6px;padding-left:1.5em}
ol.steps li{margin-bottom:5px;font-size:16px;line-height:1.5}
.warnbox{border-left:6px solid #e8532b;background:rgba(127,127,127,.13);border-radius:10px;padding:14px 16px;margin:0 0 18px}
.warnbox p:last-child{margin-bottom:0}
.hpbox p,.refsec li{max-width:80ch}
"""


def balanced(s, i, tag):
    """s[i] starts '<tag'. Return index just past its matching '</tag>'."""
    pat = re.compile(r'<(/?)%s\b[^>]*>' % tag)
    depth = 0
    for m in pat.finditer(s, i):
        if m.group(1):
            depth -= 1
            if depth == 0:
                return m.end()
        else:
            depth += 1
    raise ValueError('unbalanced ' + tag)


def one(s, sub):
    n = s.count(sub)
    assert n == 1, (n, sub[:80])
    return s.index(sub)


def cap_tags(s):
    """<h3 ...>x</h3> -> <p class="subhead" ...>x</p>, keeping attributes."""
    def rep(m):
        attrs = m.group(1)
        if 'class="' in attrs:
            attrs = attrs.replace('class="', 'class="subhead ', 1)
            return '<p' + attrs + '>'
        return '<p class="subhead"' + attrs + '>'
    s2 = re.sub(r'<h3\b([^>]*)>', rep, s)
    return s2.replace('</h3>', '</p>')


def ol(steps):
    return '<ol class="steps">\n' + ''.join('     <li>%s</li>\n' % x for x in steps) + '    </ol>'


def panel_by_title(about, title):
    """Return (start, end) of the <div class="panel"...><h3>title</h3> ... </div>."""
    m = None
    for mm in re.finditer(r'<div class="panel[^"]*"[^>]*>\s*<h3[^>]*>(.*?)</h3>', about):
        if re.sub('<[^>]+>', '', mm.group(1)).strip() == title:
            assert m is None, 'two panels ' + title
            m = mm
    assert m, 'no panel ' + title
    return m.start(), balanced(about, m.start(), 'div')


def panel_body(p):
    """Inner HTML of a panel, without its <div> and its <h3>."""
    inner = p[p.index('>') + 1: p.rindex('</div>')]
    inner = re.sub(r'^\s*<h3[^>]*>.*?</h3>', '', inner, count=1, flags=re.S)
    return inner.strip()


def panel_id(p):
    m = re.match(r'<div class="panel[^"]*"([^>]*)>', p)
    mm = re.search(r'id="([^"]+)"', m.group(1))
    return mm.group(1) if mm else None


def build(src, c):
    s = src
    for old, new, n in c.get('pre', []):
        assert s.count(old) == n, (s.count(old), old[:70])
        s = s.replace(old, new)

    # ---- CSS: every rule on h3 also styles the .subhead captions
    st = s.index('<style>'); en = one(s, '</style>')
    style = s[st:en]
    extra = []
    for m in re.finditer(r'([^{}]+)\{([^{}]*)\}', style[len('<style>'):]):
        sels = [x.strip() for x in m.group(1).split(',')]
        hs3 = [x for x in sels if re.search(r'(^|[\s>+~])h3\b', x)]
        if hs3 and '@' not in m.group(1):
            extra.append(','.join(re.sub(r'(^|[\s>+~])h3\b', r'\1.subhead', x) for x in hs3) + '{' + m.group(2) + '}')
    s = s[:en] + '\n' + '\n'.join(extra) + CSS + s[en:]

    # ---- header split
    hs = s.index('<header')
    he = balanced(s, hs, 'header')
    header = s[hs:he]
    hopen = header[:header.index('>') + 1]
    hid = re.search(r'id="([^"]+)"', hopen)
    hid = hid.group(1) if hid else None
    hclass = re.search(r'class="([^"]+)"', hopen).group(1)
    h1old = re.search(r'<h1[^>]*>(.*?)</h1>', header, re.S).group(1)
    header = header.replace('<h1>' + h1old + '</h1>', '<h1>' + c['h1'] + '</h1>') if '<h1>' + h1old in header else header
    sp = one(header, c['split'])
    # tool part ends at the wrap div's close: the last '</div>' before '</header>'
    end_wrap = header.rindex('</div>')
    tool1 = header[sp:end_wrap].rstrip() + '\n'
    newhopen = re.sub(r'\s*id="[^"]+"', '', hopen)
    newheader = newhopen + header[len(hopen):sp].rstrip() + '\n </div>\n</header>'

    # ---- the sections between header and about
    rest = s[he:]
    ab = rest.index('<section class="band sec" id="about">')
    tools_html = rest[:ab]
    abe = balanced(rest, ab, 'section')
    about = rest[ab:abe]
    tail = rest[abe:]

    # tool sections: each H2 -> H3 with steps; inner H3 -> caption
    h2s = list(re.finditer(r'<h2\b([^>]*)>(.*?)</h2>', tools_html, re.S))
    assert len(h2s) == len(c['tools']), ('tools', len(h2s), [re.sub('<[^>]+>', '', m.group(2)) for m in h2s])
    tools_html = cap_tags(tools_html)
    out = []
    pos = 0
    for m, t in zip(re.finditer(r'<h2\b([^>]*)>(.*?)</h2>', tools_html, re.S), c['tools']):
        out.append(tools_html[pos:m.start()])
        title = t.get('title') or m.group(2)
        pos = m.end()
        # the tool's own note, right under its old H2, goes above the steps
        note = re.match(r'\s*(<p class="(?:note|muted|lead)[^"]*"(?![^>]*\bid=)[^>]*>.*?</p>)', tools_html[pos:], re.S)
        lead = ''
        if note and '<p' not in note.group(1)[2:]:
            lead = note.group(1) + '\n    '
            pos += note.end()
        block = '<div class="toolhead"><h3%s>%s</h3>\n    %s%s\n   </div>' % (m.group(1), title, lead, ol(t['steps']))
        out.append(block)
    out.append(tools_html[pos:])
    tools_html = ''.join(out)

    # first tool: the old header's tool part, in a band of the header's class
    t1 = c['tool1']
    t1head = '<div class="toolhead"><h3>%s</h3>\n    %s\n   </div>\n' % (t1['title'], ol(t1['steps']))
    if t1.get('lead'):
        t1head = t1head.replace('<ol', '<p>%s</p>\n    <ol' % t1['lead'], 1)
    tool1 = cap_tags(tool1)
    trysec = ('<section class="%s" id="%s">\n <div class="wrap">\n  <div class="tryhead"><h2>Try this</h2>\n   <p>%s</p>\n  </div>\n  %s%s </div>\n</section>\n'
              % (hclass, hid or 'try-this', c['try_intro'], t1head, tool1))

    # ---- about -> background; pull panels out
    aboutinner = about
    moved = {}
    for key in ('warning', 'things', 'hp', 'refs', 'refs2'):
        title = c.get(key)
        if not title:
            continue
        a, b = panel_by_title(aboutinner, title)
        moved[key] = aboutinner[a:b]
        aboutinner = aboutinner[:a].rstrip(' ') + aboutinner[b:].lstrip('\n')
        # drop the blank line left behind
    aboutinner = re.sub(r'\n\s*\n', '\n', aboutinner)
    aboutinner = re.sub(r'<h2>.*?</h2>', '<h2>Background</h2>', aboutinner, count=1)
    if c.get('bg_intro'):
        aboutinner = aboutinner.replace('<h2>Background</h2>', '<h2>Background</h2>\n  <p class="tryhead">%s</p>' % c['bg_intro'], 1)

    # more things to try
    more = ''
    if 'things' in moved:
        more = ('<section class="band sec" id="more-things">\n <div class="wrap">\n  <div class="toolhead"><h3>More things to try</h3></div>\n  <div class="panel" style="max-width:80ch">%s</div>\n </div>\n</section>\n'
                % panel_body(moved['things']))

    # On the HP Prime
    if 'hp' in moved:
        hpbody = panel_body(moved['hp'])
    else:
        hpbody = ''
    hpsec = ('<section class="band sec hpbox" id="hp">\n <div class="wrap">\n  <h2>On the HP Prime</h2>\n  %s\n  %s\n </div>\n</section>\n'
             % (c['hp_html'], hpbody))

    # References
    if 'refs' in moved:
        rb = panel_body(moved['refs'])
        if 'refs2' in moved:
            rb = ('<p class="subhead">%s</p>\n  ' % c['refs']) + rb + ('\n  <p class="subhead" style="margin-top:14px">%s</p>\n  ' % c['refs2']) + panel_body(moved['refs2'])
    else:
        rb = c['refs_html']
    refsec = '<section class="band sec refsec" id="references">\n <div class="wrap">\n  <h2>References</h2>\n  %s\n </div>\n</section>\n' % rb

    # ---- guide: the five sections
    g = c['guide']
    warn = ''
    if 'warning' in moved:
        wid = panel_id(moved['warning'])
        warn = '<div class="warnbox"%s><p class="subhead">A fair warning</p>%s</div>\n  ' % (
            ' id="%s"' % wid if wid else '', panel_body(moved['warning']))
    guide = ['<section class="band sec guide" id="guide">\n <div class="wrap">\n']
    names = ['What it does', 'When you would use it', 'What goes in', 'What comes out', 'What the results mean']
    for k, name in enumerate(names):
        body = g[k]
        guide.append('  <h2>%s</h2>\n  %s%s\n' % (name, warn if k == 0 else '', body))
    guide.append(' </div>\n</section>\n')
    guide = ''.join(guide)

    # ---- footer note
    for old, new, n in c.get('post', []):
        pass
    new = (s[:hs] + newheader + '\n\n' + guide + '\n' + trysec + tools_html.lstrip('\n').rstrip() + '\n\n'
           + more + '\n' + aboutinner + '\n\n' + hpsec + '\n' + refsec + tail.lstrip('\n').replace('', '', 0))
    # keep the blank line before the footer
    new = new.replace('</section>\n<footer', '</section>\n\n<footer')
    for old, newt, n in c.get('post', []):
        assert new.count(old) == n, (new.count(old), old[:70])
        new = new.replace(old, newt)
    return new


def check(newhtml):
    """Heading order: one H1, no skipped level, H3 only after an H2, no H4."""
    hs = [(int(m.group(1)), re.sub('<[^>]+>', '', m.group(2)).strip()) for m in re.finditer(r'<h([1-6])\b[^>]*>(.*?)</h\1>', newhtml, re.S)]
    assert hs[0][0] == 1 and sum(1 for l, _ in hs if l == 1) == 1, hs[:3]
    prev = 1
    for l, t in hs[1:]:
        assert l in (2, 3), (l, t)
        assert l <= prev + 1, ('skip', l, t)
        prev = l
    h2 = [t for l, t in hs if l == 2]
    return hs, h2


def ids(h):
    return re.findall(r'\bid="([^"]+)"', h)


def id_check(old, new):
    o, n = ids(old), ids(new)
    dup = sorted(x for x in set(n) if n.count(x) > 1)
    assert not dup, ('duplicate ids', dup)
    lost = sorted(set(o) - set(n))
    assert not lost, ('lost ids', lost)
    # every $('x') / getElementById('x') target exists
    used = set(re.findall(r"\$\('([A-Za-z][\w-]*)'\)", new)) | set(re.findall(r"getElementById\('([\w-]+)'\)", new))
    missing = sorted(u for u in used if u not in n and u in o)
    assert not missing, ('missing', missing)
    # every #anchor link points somewhere
    links = set(re.findall(r'href="#([\w-]+)"', new))
    bad = sorted(l for l in links if l not in n)
    assert not bad, ('bad anchors', bad)
    return len(n)
