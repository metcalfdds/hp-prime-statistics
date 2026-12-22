"""make_docs.py REPO -- round 104: puts the five Labs' new screens, keys and limits into their notes files (exact replacements, each found once)."""
import sys,re
D=sys.argv[1]+'/math-theory-claude/'
NOT='Not yet Checked on the Virtual Calculator in this version.'
COMMON='''Every screen now has a Help key, a Menu key (back to the list of screens) and,
on the menu, Quit. The Lab opens with a page that says what it is for and what
to do first. A form asks again when a number is outside its limits or is not a
number, and says which numbers are allowed. A last page of the About section
names the sources, the license and the use of AI.
'''
A={}
A['GoldbachLab']=('version 1.0, December 18, 2026','version 1.01, December 22, 2026','''- Its routines have new names (GDB...), so that they cannot clash with GlassLab.
- One Even Number: New, n-2, n+2, Pairs (the full list), Help, Menu.
- Try Each Prime: Next, Run, Help, Menu. Run now takes at most about 100 steps,
  whatever n is: for a large n it tries the primes in between without showing
  them, and still marks each one on the strip. Before, n = 20,000 (1,229 primes)
  would have run for many minutes. Left, Down and minus do nothing here.
- The Goldbach Comet: Comet, Ratio, New, Help, Menu. The counting adds up whole
  lists at once, and takes about an eighth of the steps it took.
- About the Conjecture says that Goldbach and Euler came to the two-prime
  statement together (Goldbach's letter of 7 June 1742, Euler's reply of 30 June).
''')
A['PerfectNumberLab']=('version 1.0, December 18, 2026','version 1.02, December 22, 2026','''- Its routines have new names (PNL...): the old ones clashed with PvsNPLab_Claude.
- One Number: New, n-1, n+1, Perfect, Help, Menu. Up and Down turn the pages of
  a long list of divisors (More is gone, and so is the jump by 10).
- Classify 1 to N starts at N = 5,000 (it was 10,000; you can still type 10,000).
  The sieve works on whole lists, and takes about a sixth of the steps it took.
- Euclid and Mersenne: Table, Patterns, Help, Menu.
- Aliquot Chains: from the plot, Left and Right open the list where it was left.
''')
A['PrimeRaceLab']=('version 1.0, December 18, 2026','version 1.02, December 22, 2026','''- N starts at 30,000 (it was 100,000; you can still type 100,000). The first
  race then comes up after about a tenth of the steps it took before.
- A race already counted is kept: Log, Linear, Zoom, Full, Help and a key that
  does nothing no longer count again.
- The Race Mod 10 says what its scale counts (primes above a quarter), and its
  curves stay clear of the labels.
- The word for a group of primes is "team" on every page.
- One more Home variable: PR_LeadL, the kept race.
''')
A['PrimeSpiralLab']=('version 1.0, December 18, 2026','version 1.01, December 22, 2026','''- The Ulam Spiral: Start, Zoom, Diag, Random, Help, Menu. Start opens a menu:
  type a number, Euler (41, with the diagonal), or back to 1. The spiral is
  drawn arm by arm from the list of primes, in about a fourteenth of the steps.
- Random dots stay as they are when you look at Help or cancel Start.
- Prime-Rich Formulas: Formula, Values, List, Help, Menu. Values are 10 to
  1,000, and when they would pass 100,000,000 the message says how many you can
  have. The list has two columns when its values are long.
- Real vs Random starts with 25 random spirals of 49 x 49 (it was 50 of
  99 x 99). Its words now say that a small p is strong evidence, not proof.
- A 7 x 7 view with no prime in it (first at start 19,610) no longer stops the
  program.
- More Home variables: PS_Lit, PS_LitKey and PS_Shown, the kept spiral.
''')
A['TwinPrimeLab']=('version 1.0, December 18, 2026','version 1.01, December 22, 2026','''- One wrong number on the screen is right now: Number Grid said that about 8.5
  twin pairs were expected from 1 to 100. The Hardy-Littlewood integral gives
  13.5, as Count vs Prediction always said.
- Twin Primes up to N: New, Back, Next, Last (First on the last page), Help,
  Menu. Up and Down also jump to the first and the last page.
- Count vs Prediction: New, Log or Linear, Ratio or Count, Help, Menu.
- Gaps Between Primes: Hist, Table, New, Help, Menu.
- Number Grid: New, -100, +100, +1000, Help, Menu. Any number from 1 to 100,000
  can be typed, and the grid shows the block that holds it.
- The sieve and the list work on whole lists, in about half the steps.
''')
R={'TwinPrimeLab':[('- Grid 1 to 100: 25 primes, 8 twin pairs, about 8.5 expected.','- Grid 1 to 100: 25 primes, 8 twin pairs, about 13.5 expected.')],
'PerfectNumberLab':[],'PrimeRaceLab':[],'GoldbachLab':[],'PrimeSpiralLab':[('Run, Start, Reps (10 to 200, default 50), 49x49/99x99, Exit','Run, Start, Reps (10 to 200, default 25), 49x49/99x99, Help, Menu')]}
for k,(a,b,txt) in A.items():
    f=D+k+'_Claude_notes.txt'; t=open(f,encoding='utf-8').read(); head=t.split('\n',1)[0]
    v=b.split(',')[0]
    h2=re.sub(r'\(version [^)]*\)','('+b+')',head); assert h2!=head,(k,head)
    t=t.replace(head,h2,1)
    new='New in '+v+'\n'+NOT+' It was run in\na test program on a PC, not on a calculator (verify/round104/ says how), so the\nnumbers of steps below are counts, not times on a real Prime.\n'+COMMON+txt+'''The five screens below are described as they were before this version. Where a line
names another key, start value or limit, the list above is right.

'''
    new=new.replace('The five screens below','The screens below')
    i=t.index('\n\n')+2; assert t.count('What it is\n')==1
    t=t.replace('What it is\n',new+'What it is\n',1)
    for x,y in R[k]:
        assert t.count(x)==1,(k,x,t.count(x)); t=t.replace(x,y)
    # keys: the last soft key is Menu now, in every list of keys
    n0=len(re.findall(r'\bExit\b',t)); t=re.sub(r'\bExit\b','Help, Menu',t); t=t.replace('Help, Help, Menu','Help, Menu')
    m=[l for l in t.split('\n') if len(l)>82]
    open(f,'w',encoding='utf-8').write(t); print(k,h2,'Exit ->',n0,'long lines',len(m),m)
