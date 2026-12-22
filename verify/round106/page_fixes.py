"""page_fixes.py -- round 106: the fixes that belong to one page each, and those that several pages share.

    python verify/round106/page_fixes.py           # changes the pages and notes where they stand; a second run changes nothing
    python verify/round106/page_fixes.py --list    # prints each fix: file, name, reason
    python verify/round106/page_fixes.py --seal    # (for the author) writes down what each file is before and after

The fixes for one page are data: page_fixes.json holds, for each, the file, the reason in one sentence, and the exact old
text and new text, in the order in which they are made.  An old text must occur in its file exactly as often as stated
(once, unless the entry says otherwise), or the script stops and changes nothing.

What several pages share is done here:
   1. Back.      Browsers put back what a reader had chosen when the reader returns with the Back button, but the pages
                 work everything out afresh.  Every control now carries autocomplete="off", so that it starts afresh too.
   2. Touch.     A finger that starts on a chart can scroll the page (touch-action was "none" on 11 pages).
   3. Reading.   A chart that a mouse can read can now be read by a tap and by the arrow keys (function readable).
   4. Focus.     The ring that shows where the keyboard is also shows on charts and on boxes that scroll.
   5. Pictures.  A chart with a description is marked as a picture, so that a screen reader speaks the description.
   6. Leftover.  Eleven pages ended with a small script from the preview they were first built in.  It did nothing here.
   7. Headings.  Nothing: round 103 gave every page one heading plan.
   8. Boxes.     A box too small for what it holds scrolls.  Then, and only then, the keyboard can stop at it, and a
                 screen reader hears its name (function scrolls).
   9. Messages.  A message about a wrong entry is spoken by a screen reader, as the CipherLab pages already did; three
                 such messages had their faint orange written in the tag, where contrast_fix.py did not look.
  10. Chosen.    On the CipherLab pages a chosen button was shown by its colour only; it now says so too (aria-pressed).
  11. Title.     The width a title may take is measured from its own box and no longer from the window, whose scroll bar
                 takes room as well; and where a title gets small, the headings of the sections do not outgrow it.
  12. Older.     A browser from before the spring of 2024 (an iPad that stays at iOS 16, Windows 7, some school
                 Chromebooks) does not know the colour pairs light-dark(...): there the band behind each title was gone,
                 and the title, the introduction and the first boxes were white on white.  For such a browser the pairs
                 are now written out as plain colours, light or dark as the reader has it (test: pages_old.js).
  13. Font.      A page showed nothing until the server of its web font had answered; when that server hung, the page
                 stayed blank.  After two and a half seconds the page now goes on in the reader's own font.
  14. Frames.    math-labs/index.html shows each Math Lab in a frame, which on a small phone is 248 pixels wide; the
                 panels of the notes could not get narrower than 260, and the ends of their lines were cut off.  A long
                 name, such as PerfectNumberLab_Claude, may now break when it does not fit.
  15. Paper.     Browsers leave dark backgrounds out when they print, so the white title and introduction came out pale
                 gray, and white words in the first chart not at all.  The band behind them is now printed as well.
  16. Steps.     The numbered steps that round 103 added were lists of the class "steps", a name that LogicLab, EuclidLab
                 and FirstDigitLab used already for something else: on LogicLab the first steps were white on white and
                 had no numbers, on the other two the names of the buttons were too faint.  Their class is now "howto".
"""
import hashlib, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
DATA = os.path.join(HERE, 'page_fixes.json'); D = json.load(open(DATA, encoding='utf-8')); FIXES = D['fixes']; SEAL = D.get('files', {})
if '--list' in sys.argv:
    for f in FIXES: print('%-52s %-6s %s' % (f['file'], f['id'], f['why']))
    sys.exit()

# The charts that can be read: (canvas, the line that gives the reading, read up and down as well)
READ = {
 'CollatzLab': [('trajC', 'trajR', 0), ('scatC', 'scatR', 0)], 'FirstDigitLab': [('mainC', 'mainR', 0)],
 'GoldbachLab': [('arcC', 'arcR', 0), ('cometC', 'cometR', 0), ('ratioC', 'ratioR', 0)], 'LogicLab': [('vsC', 'vsRead', 1)],
 'PerfectNumberLab': [('histC', 'histR', 0), ('trendC', 'trendR', 0), ('chainC', 'chR', 0)], 'PrimeRaceLab': [('raceC', 'raceR', 0)],
 'PrimeSpiralLab': [('spC', 'spR', 1), ('fC', 'fR', 0), ('skC', 'skR', 1)], 'RiemannLab': [('lineC', 'lineR', 0), ('stripC', 'stripR', 1), ('primeC', 'primeR', 0)],
 'TwinPrimeLab': [('cntC', 'cntR', 0), ('gapC', 'gapR', 0)],
}
# The boxes that may scroll, each with its spoken name
BOXES = {
 'CipherLab1': {'#breakText': 'The message read back with this shift', '#shiftLocked': 'The text locked with this shift', 'around #colTbl': 'The columns', '#keyBack': 'The message read back with this key', '#keyLocked': 'The text locked with this key', '#enWhole': 'The message through the machine', 'around #homoTbl': 'The codes for each letter', '#homoLocked': 'The locked message', '#homoBack': 'The message read back with the table'},
 'CipherLab2': {'around #euTbl': "Euclid's algorithm", 'around #lockTbl': 'Locking, step by step', 'around #unlockTbl': 'Unlocking, step by step', '#pBox': 'The prime p', '#qBox': 'The prime q', '#nBox': 'The public number n', '#dBox': 'The private key d', '#blkText': 'The text of the block', '#mBox': 'The block as one number, m', '#cBox': 'The locked block, c', '#uBox': 'The unlocked number', '#uText': 'The unlocked text', '#chkA': 'Block 1 locked, bits from the left', '#chkB': 'Block 1 locked, bits from the right', '#pwOut': 'The answer'},
 'CipherLab3': {'around #tryTbl': 'The divisions tried, one row each', 'around #walkTbl': 'The walk, one row for each turn', '#nBox': 'The public number n', '#cBox': 'The first locked block', '#pBox': 'The prime p', '#qBox': 'The prime q', '#dBox': 'The private key d', '#textBox': 'The message that was read', 'around #fitTbl': 'The fitted lines', 'around #strTbl': 'The fitted lines, stretched'},
 'CipherLab4': {'around #chkTbl': 'Two ways to one fingerprint', 'around #gofTbl': 'The nine classes of counts', 'around #evenTbl': 'Draws for a 50% probability of two alike', 'around #fitTbl': 'The fitted lines', 'around #reachTbl': 'How long a fingerprint must be', '#sigBox': 'The signature', '#nBox': 'The public number n'},
 'CipherLab5': {'#slSig': 'The signature', '#slLock': 'The locked blocks', '#slEnv': 'The envelope', 'around #maskTbl': 'The eight masks', 'around #exTbl': 'The counts'},
 'CollatzLab': {'#stepTrail': 'The numbers so far'}, 'EuclidLab': {'#stepL': 'The division steps', 'around #fibT': 'The smallest pair for each number of steps'},
 'FirstDigitLab': {'around #tbl': 'The counts for each digit'}, 'GoldbachLab': {'#pairTrail': 'The pairs', '#tryTrail': 'The pairs found'},
 'LogicLab': {'#ttBox': 'The truth table', '#eqBox': 'The two statements, row by row', '#arBox': 'The argument, row by row', '#vsBox': 'The regions of the diagram'},
 'PerfectNumberLab': {'#oneD': 'The divisors', 'around #perfT': 'The first eight perfect numbers', '#amiL': 'The amicable pairs', '#chList': 'Every term of the chain'},
 'PiDigitsLab': {'around #score': 'The five tests', 'around #cmpT': 'The six sources compared'},
 'PrimeRaceLab': {'around #tTab': 'The count for each class', 'around #pTab': 'The pairs of last digits'},
 'RiemannLab': {'around #zeroT': 'The first 15 zeros', 'around #piT': 'The estimates, one row for each x'},
 'TwinPrimeLab': {'#pairL': 'The twin pairs up to N'},
}
# The statement after which the shared functions are written: the last thing each page's script does as it opens
FONTS = 'if(document.fonts&&document.fonts.ready)document.fonts.ready.then(redraw);\n'
AFTER = {
 'CipherLab1': FONTS, 'CipherLab2': FONTS, 'CipherLab3': FONTS, 'CipherLab4': FONTS, 'CipherLab5': FONTS,
 'CollatzLab': 'updTraj();stepStart();runRange();\n', 'EuclidLab': 'fibTable();run();draw(false);drawLame();drawGrid();\n', 'FirstDigitLab': 'layout();run();simRun();\n',
 'GoldbachLab': "new MutationObserver(recolor).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});\n", 'LogicLab': 'runAll();\n',
 'PerfectNumberLab': "ro.observe($('histC'));ro.observe($('trendC'));ro.observe($('chainC'));\n", 'PiDigitsLab': 'setTimeout(run,30);\n', 'PrimeRaceLab': '\nupdN();\n',
 'PrimeSpiralLab': "mo.observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});\n", 'RiemannLab': 'updLine();lastW=document.body.clientWidth;buildStrip();runZeros(1000);updPrimes();\n',
 'TwinPrimeLab': 'updN();drawGrid();\n',
}
READABLE = r"""
// Reading a chart without a mouse. A tap reads the place touched. With the keyboard, Tab to the chart: each press of an
// arrow key moves on to the next reading, and a screen reader speaks it. Home and End go to the two ends.
function readable(id,out,twoWay){
  const c=$(id),o=$(out),box=()=>c.getBoundingClientRect(),in01=v=>Math.min(1,Math.max(0,v));
  let x=twoWay?.5:0,y=.5,last=o.textContent;                      // the place, and the reading it gave
  const from=e=>{const b=box();x=in01((e.clientX-b.left)/b.width);y=in01((e.clientY-b.top)/b.height);};
  const point=()=>{const b=box();c.dispatchEvent(new PointerEvent('pointermove',{clientX:b.left+x*b.width,clientY:b.top+y*b.height}));};
  const say=()=>{c.setAttribute('aria-valuenow',Math.round(100*x));c.setAttribute('aria-valuetext',o.textContent);};
  c.tabIndex=0;c.setAttribute('role','slider');c.setAttribute('aria-label',c.getAttribute('aria-label')+'. The arrow keys read it.');say();
  new MutationObserver(say).observe(o,{childList:true,characterData:true,subtree:true}); // the line also changes without a key: a new number, another scale
  const note=e=>{if(e.isTrusted)last=o.textContent;};c.addEventListener('pointerdown',note,true);c.addEventListener('pointermove',note,true); // the words before the chart answers
  c.addEventListener('pointerdown',e=>{const px=x,py=y;from(e);point();if(o.textContent===last){x=px;y=py;}last=o.textContent;say();}); // keep only a place that gave a reading
  c.addEventListener('pointermove',e=>{if(e.isTrusted&&o.textContent!==last){last=o.textContent;from(e);say();}});
  c.addEventListener('keydown',e=>{
    if(e.altKey||e.ctrlKey||e.metaKey)return;
    if(e.key==='Home'||e.key==='End'){                            // the very edge may be outside the chart: come inward to the first reading
      e.preventDefault();const was=o.textContent,d=e.key==='End'?-1:1,b=box();x=d<0?1:0;if(twoWay)y=.5;o.textContent='';point();
      while(!o.textContent){const nx=in01(x+d/b.width);if(nx===x)break;x=nx;point();}
      if(!o.textContent){x=y=.5;point();}if(!o.textContent)o.textContent=was;last=o.textContent;return;}
    const d={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[e.key];if(!d||(d[1]&&!twoWay))return;
    e.preventDefault();if(e.repeat&&performance.now()-e.timeStamp>100)return; // a held key does not run on after it is let go
    const was=o.textContent,b=box(),least=e.repeat?4:1;point();if(o.textContent!==was){last=o.textContent;return;} // new numbers: first read the place one stands at
    let now=was,gx=x,gy=y;
    for(let i=1;;i++){const nx=in01(x+d[0]/b.width),ny=in01(y+d[1]/b.height),edge=nx===x&&ny===y;x=nx;y=ny;point();
      if(o.textContent!==now){now=o.textContent;gx=x;gy=y;}
      if(edge||(i>=least&&now!==was))break;}
    x=gx;y=gy;if(now===was){o.textContent='';point();if(!o.textContent){x=y=.5;point();}if(!o.textContent)o.textContent=was;}
    last=o.textContent;});                                        // past the last reading: stay at it. A place that gives none any more (a new map, a smaller window): the middle
}
"""
SCROLLS = r"""
// A box too small for what it holds scrolls. Then, and only then, the keyboard can stop at it, and a screen reader hears its name.
function scrolls(names){
  for(const q in names)for(const b of q.startsWith('around ')?[document.querySelector(q.slice(7)).closest('.tblbox,.scroll')]:document.querySelectorAll(q)){
    const say=[['tabindex','0'],['aria-label',names[q]]];if(b.tagName!=='OL')say.push(['role','region']);
    const look=()=>{const s=b.scrollHeight>b.clientHeight+1||b.scrollWidth>b.clientWidth+1;for(const [a,v] of say)s?b.setAttribute(a,v):b.removeAttribute(a);};
    const ro=new ResizeObserver(look);ro.observe(b);if(b.firstElementChild)ro.observe(b.firstElementChild);new MutationObserver(look).observe(b,{childList:true,characterData:true,subtree:true});look();}
}
"""
OLDER = r"""
<script id="older">
// A browser from before the spring of 2024 does not know light-dark(). For it the pairs are written out as plain colors, light or dark as the reader has it.
if(!CSS.supports('color','light-dark(red,red)')){
  const st=document.querySelector('style'),css=st.textContent,mq=matchMedia('(prefers-color-scheme: dark)');
  const put=()=>{st.textContent=css.replace(/light-dark\(([^,()]+),([^,()]+)\)/g,mq.matches?'$2':'$1');};put();mq.addEventListener('change',put);}
</script>"""
NOWAIT = '<script id="nowait">/* the page waits for its font no longer than this */setTimeout(()=>{for(const l of document.querySelectorAll(\'link[rel=stylesheet]\'))if(!l.sheet)l.remove();},2500);</script>\n'
sha = lambda t: hashlib.sha1(t.encode('utf-8')).hexdigest()[:16]
js = lambda s: "'" + s.replace('\\', '\\\\').replace("'", "\\'") + "'"

files = {}
def load(rel):
    if rel not in files:
        raw = open(os.path.join(ROOT, *rel.split('/')), 'rb').read(); crlf = b'\r\n' in raw
        t = raw.decode('utf-8').replace('\r\n', '\n'); files[rel] = [t, t, crlf, [], SEAL.get(rel, [0, 0])[1] == sha(t)]          # the last: it is as it should be already
    return files[rel]

for f in FIXES:
    F = load(f['file'])
    if F[4]: continue
    for e in f['edits']:
        n, count = F[0].count(e['old']), e.get('count', 1)
        assert n == count, '%s %s: the old text occurs %d times, not %d: %s' % (f['file'], f['id'], n, count, e['old'][:90])
        F[0] = F[0].replace(e['old'], e['new'])
    F[3].append(f['id'])

for d in ('cipherlab', 'math-theory-claude'):
    for name in sorted(os.listdir(os.path.join(ROOT, d))):
        if not name.endswith('.html'): continue
        rel = d + '/' + name; F = load(rel); t = F[0]; lab = 'CipherLab5' if name == 'index.html' else name.split('_Claude')[0]
        if F[4]: continue
        def once(old, new, what):
            global t
            assert t.count(old) == 1, '%s, %s: %d times, not once' % (rel, what, t.count(old)); t = t.replace(old, new)
        # 1. controls start afresh after Back
        a = t.index('<script>'); head, rest = t[:a], t[a:]
        new = re.sub(r'<(input|select|textarea)\b(?![^>]*\bautocomplete=)([^>]*)>', r'<\1\2 autocomplete="off">', head)
        if new != head: F[3].append('Back x%d' % (new.count('autocomplete="off"') - head.count('autocomplete="off"')))
        head = new
        # 9. messages about a wrong entry are spoken, and are dark enough
        new = re.sub(r'<(div|p|span) class="err"(?![^>]*\baria-live=)', r'<\1 class="err" aria-live="polite"', head)
        new = re.sub(r'(<div class="err"[^>]*style="color:var\(--acc)ent\)', r'\1tx)', new)
        if new != head: F[3].append('messages x%d' % (new.count('aria-live=') - head.count('aria-live=')))
        t = new + rest
        # 2. a finger on a chart can scroll the page
        if 'touch-action:none' in t: once('touch-action:none', 'touch-action:pan-y pinch-zoom', 'touch'); F[3].append('touch')
        # 3. charts read by a tap and by the keyboard; 8. boxes that scroll
        add = ''
        if lab in READ: add += READABLE.lstrip('\n') + ''.join("readable('%s','%s'%s);" % (c, o, ',true' if two else '') for c, o, two in READ[lab]) + '\n'; F[3].append('readable x%d' % len(READ[lab]))
        if lab in BOXES: add += SCROLLS.lstrip('\n') + 'scrolls({' + ','.join(js(q) + ':' + js(n) for q, n in BOXES[lab].items()) + '});\n'; F[3].append('boxes x%d' % len(BOXES[lab]))
        if add: once(AFTER[lab], AFTER[lab] + add, 'the place for the shared functions')
        # 4. the focus ring on charts and boxes
        once('button:focus-visible,', 'button:focus-visible,[tabindex]:focus-visible,', 'the focus ring rule'); F[3].append('ring')
        # 5. a described chart is a picture
        new = re.sub(r'<canvas(?![^>]*\brole=)([^>]*\baria-label=)', r'<canvas role="img"\1', t)
        if new != t: F[3].append('picture x%d' % (new.count('role="img"') - t.count('role="img"'))); t = new
        # 6. the leftover preview script
        new = re.sub(r'\n?<script type="module">const h=self\.claude\?\.hot,.*?</script>', '', t, flags=re.S)
        if new != t: assert t.count('self.claude?.hot') == 1; F[3].append('leftover'); t = new
        # 10. a chosen button says so
        out, i, n = '', 0, 0
        for m in re.finditer(r"(\w+)\.classList\.toggle\('on',", t):
            j, deep = m.end(), 1
            while deep: deep += (t[j] == '(') - (t[j] == ')'); j += 1
            out += t[i:m.start()] + "%s.setAttribute('aria-pressed',%s)" % (m.group(1), t[m.start():j]); i = j; n += 1
        if n: t = out + t[i:]; F[3].append('chosen x%d' % n)
        # 11. the title's width
        new = re.sub(r'\nh1\{font-size:min\(clamp\(34px,5vw,52px\),calc\(\(100vw - 2\*max\(5vw,16px\)\)/([\d.]+)\)\)', r'\n.top .wrap{container-type:inline-size}\nh1{font-size:min(clamp(34px,5vw,52px),calc((100vw - 2*max(5vw,16px))/\1));font-size:min(clamp(34px,5vw,52px),calc(100cqw/\1))', t)
        if new != t:
            k = float(re.search(r'100cqw/([\d.]+)', new).group(1)); t = new; F[3].append('title')
            if k > 11.4: once('h2{font-size:clamp(26px,3.4vw,36px)', 'h2{font-size:max(clamp(20px,6vw,26px),min(3.4vw,36px))', 'the section headings')
        # 12. older browsers
        css = t[t.index('<style>'):t.index('</style>')]; assert t.count('<style') == 1 and len(re.findall(r'light-dark\([^,()]+,[^,()]+\)', css)) == css.count('light-dark('), rel + ': a colour pair of another shape'
        assert not re.search(r'light-dark\([^.)]', t[t.index('</style>'):]), rel + ': a colour pair outside the style sheet'
        t = t.replace('// a colour by its name', '// a color by its name')
        once('</style>', '</style>' + OLDER, 'the end of the style sheet'); F[3].append('older')
        # 13. the font
        once('<link href="https://fonts.googleapis.com/css2', NOWAIT + '<link href="https://fonts.googleapis.com/css2', 'the link to the font'); F[3].append('font')
        # 14. the panels in a narrow frame, and long names
        once('overflow-x:clip}', 'overflow-x:clip;overflow-wrap:break-word}', 'the rule for the page')
        if 'minmax(260px,1fr)' in t: t = t.replace('minmax(260px,1fr)', 'minmax(min(100%,260px),1fr)'); F[3].append('panels')
        # 16. the numbered steps have a class of their own
        own = '<ol class="steps">\n     <li>Pad the message to whole blocks of 64 bytes.'                # a list "steps" that CipherLab4 had before; it keeps its name
        n = t.count('<ol class="steps">') - t.count(own); assert n >= 4, (rel, n); t = t.replace('<ol class="steps">', '<ol class="howto">').replace(own.replace('steps', 'howto', 1), own)
        once('ol.steps{margin:0 0 6px;padding-left:1.5em}', 'ol.howto{margin:0 0 6px;padding-left:1.5em}', 'the rule for the steps'); once('ol.steps li{margin-bottom:5px;font-size:16px;line-height:1.5}', 'ol.howto li{margin-bottom:5px;font-size:16px;line-height:1.5}', 'the rule for one step'); F[3].append('steps x%d' % n)
        # 15. the band behind the title is printed
        once('.top{background:var(--band);color:var(--bandink)}', '.top{background:var(--band);color:var(--bandink);-webkit-print-color-adjust:exact;print-color-adjust:exact}', 'the band behind the title'); F[3].append('paper')
        F[0] = t

if '--seal' in sys.argv:
    D['files'] = {rel: [sha(F[1]), sha(F[0])] for rel, F in sorted(files.items())}
    json.dump({'files': D['files'], 'fixes': FIXES}, open(DATA, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1); print('sealed: %d files' % len(files)); sys.exit()
changed = 0
for rel in sorted(files):
    t, t0, crlf, did, done = files[rel]
    if t == t0: continue
    changed += 1; assert rel not in SEAL or SEAL[rel][1] == sha(t), rel + ' does not come out as it should'
    open(os.path.join(ROOT, *rel.split('/')), 'wb').write((t.replace('\n', '\r\n') if crlf else t).encode('utf-8'))
    print('%-52s %s' % (rel, ', '.join(did)))
print('%d files changed' % changed)
