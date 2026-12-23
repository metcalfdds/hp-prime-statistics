"""Desktop checks, with the supplied PPL interpreter and the Prime fact patches."""
from math import isqrt, isclose
from pathlib import Path
from ppl_run_v3e import Harness, CANCEL
from first_pages_off import Harness      # round 133: the two new pages off (test_first_pages.py runs them on)
import prime_facts_v1

prime_facts_v1.apply()

SOURCE = Path(__file__).resolve().parents[1] / "programs" / "GoldbachLab_Combined.txt"
PRIMES = [n for n in range(2,50001) if all(n % d for d in range(2,isqrt(n)+1))]
PRIME_SET = set(PRIMES)

def reference(n):
    out = []
    for p in PRIMES:
        if 2*p > n:
            break
        if n-p in PRIME_SET:
            out.append([p,n-p])
    return out

def launch(choices, entries, taps):
    h = Harness(str(SOURCE), strict=True, stale_keys=True, stall_limit=2000)
    settings = dict(HAngle=1., HFormat=2., HSeparator=1., Entry=1.)
    h.globals_.update(settings)
    h.choose(*choices, 5)
    for entry in entries:
        h.answer(entry)
    for key in taps:
        h.tap(53*key-26,230)
    h.call("GoldbachLab_Combined")
    assert not any(h.leftover()), h.leftover()
    assert all(h.globals_[k] == v for k,v in settings.items())
    assert all("stopped on a calculation" not in m.text for m in h.msgboxes)
    return h

def test_goldbach():
    h = Harness(str(SOURCE),strict=True, stale_keys=True)
    primes = h.execute("jgl_GLSieve(50000)")
    assert primes == PRIMES
    assert isclose(h.call("jgl_GLEst",100),7.07675,abs_tol=1e-5)
    for n in (4,6,8,10,100,126,128,210,1000,10000,10002,20000,49140,50000):
        pairs = reference(n)
        assert h.call("jgl_GLPairs",n,primes) == [v[0] for v in pairs]
        assert h.globals_["jgl_GL_N"] == n
        assert h.globals_["jgl_GL_Count"] == len(pairs)
        assert h.globals_["jgl_GL_Pairs"].rows == pairs
    print("PASS 5,133 primes, 14 pair sets and the estimate at 100")
    for lo,hi in ((4,4),(6,6),(4,5000),(9998,10008),(49002,50000)):
        expected = [[n,len(reference(n))] for n in range(lo,hi+1,2)]
        assert h.call("jgl_GLBatch",lo,hi,primes) == [row[1] for row in expected]
        assert h.globals_["jgl_GL_Data"].rows == expected
        assert h.globals_["jgl_GL_Counts"] == [row[1] for row in expected]
        print("PASS Comet",lo,hi,"peak",max(expected,key=lambda row:row[1]))
    # New, Pairs, next page, back to chart, exit.
    h = launch([1],[[20000]],[1,4,2,6,6])
    assert h.globals_['jgl_GL_Pairs'].rows == reference(20000)
    assert any("page 2 of 8" in t.text for t in h.texts)
    lines = [s.args for s in h.screens[-1].shapes if s.cmd=='LINE_P' and s.args[1]==64 and s.args[3]==180]
    assert lines[-1][:4] == lines[-2][:4] and lines[-1][4] == 0xC80000
    print("PASS paged pairs and red drawn last at 20,000")
    # Step past the even argument, finish, replay, then finish a larger search.
    h = launch([2,2],[[100],[50000]],[1,3,1,3,6,3,6])
    assert any("3 + 97" in t.text for t in h.texts)
    assert any("Pairs for 100 = 6" in t.text for t in h.texts)
    assert any("Pairs for 50,000 = 450" in t.text for t in h.texts)
    assert h.globals_["jgl_GL_Pairs"].rows == reference(50000)
    h = launch([2],[[10]],[2,6])
    assert any("Pairs for 10 = 2" in t.text for t in h.texts)
    print("PASS search step, Run, Finish, Again, upper bound")
    h = launch([3],[[4,4],CANCEL,[4,2000],[49994,50000]],[2,3,3,2,3,6])
    assert any("ratio starts" in t.text for t in h.texts)
    assert any("Most 91 at 1,890" in t.text for t in h.texts)
    assert any("Upper half" in t.text for t in h.texts)
    assert h.globals_["jgl_GL_Data"].rows == [[n,len(reference(n))] for n in range(49994,50001,2)]
    print("PASS ratio, cancelled New, repeated New and updated exports")
    h = launch([2,3,3,4],[[101],[49000,50000],CANCEL],[2,2,2,2,6])
    assert len(h.msgboxes)==2
    assert any("Things to Try" in t.text for t in h.texts)
    print("PASS invalid bounds, Cancel and five About pages")

if __name__ == '__main__':
    test_goldbach()
