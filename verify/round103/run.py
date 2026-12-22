import sys, importlib, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'cfg'))
import engine
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
for name in sys.argv[1:]:
    m = importlib.import_module(name)
    p = os.path.join(REPO, m.file)
    src = open(p, encoding='utf-8').read()
    new = engine.build(src, m.c)
    hs, h2 = engine.check(new)
    exp = ['What it does','When you would use it','What goes in','What comes out','What the results mean','Try this','Background','On the HP Prime','References']
    assert h2 == exp, h2
    engine.id_check(src, new)
    open(p, 'w', encoding='utf-8').write(new)
    print(name, 'OK', len(hs), 'headings;', sum(1 for l,_ in hs if l == 3), 'H3')
