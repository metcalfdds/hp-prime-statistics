#!/usr/bin/env python3
"""make_fratiolab.py -- writes candidates/FRatioLab_beta_ver01.txt from fratio_template.tmpl and the helper routines of OutbreakLab beta ver01
(numbers as text, waiting for a key or a finger, pages of text), under this program's own prefix."""
import io, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)) + os.sep; REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import make_outbreaklab
def build():
    o=make_outbreaklab.build()[0]
    a=o.index('// ------------------------------------------------------------\n// SMALL HELPERS: numbers as text'); b=o.index('// ------------------------------------------------------------\n// THE SUPPER OF 1940')
    s=o[a:b]
    i=s.index('// A minute after midnight as a time of day'); j=s.index('// ------------------------------------------------------------\n// WAITING FOR A KEY'); s=s[:i]+s[j:]
    i=s.index('// A difference with its sign'); j=s.index('// The width in pixels of a text in font 1'); s=s[:i]+s[j:]
    s=re.sub(r'\bob(?=[A-Z])','fq',s.replace('obF(','fqF2('))
    assert 'OB_V' not in s and 'fqSg' not in s and 'fqTm' not in s and not re.search(r'\bob[A-Z]',s),'left'
    t=io.open(HERE+'fratio_template.tmpl',encoding='utf-8').read(); assert t.count('@@HELPERS@@\n')==1
    return t.replace('@@HELPERS@@\n',s)
if __name__=='__main__':
    t=build(); p=os.path.join(REPO,'candidates','FRatioLab_beta_ver01.txt')
    io.open(p,'w',encoding='utf-8',newline='\n').write(t); print(p,len(t),'characters',t.count('\n'),'lines')
