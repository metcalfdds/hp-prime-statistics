"""Verify the actual combined PPL in the HP Prime desktop harness.

Set HPKIT to hp-prime-kit and place the project's tools on PYTHONPATH.
The reference arithmetic below uses independent divisor pairs and fractions.
"""
from fractions import Fraction
from functools import lru_cache
from math import isqrt
from pathlib import Path

import prime_facts_v1
from ppl_run_v3e import CANCEL, Harness
from first_pages_off import Harness      # round 133: the two new pages off (test_first_pages.py runs them on)

prime_facts_v1.apply()
SRC = Path(__file__).resolve().parents[1] / 'programs' / 'PerfectNumberLab_Combined.txt'


def lab():
    return Harness(str(SRC), strict=True, stale_keys=True)


def displayed(h):
    return [t.text for t in h.texts]


def visible(h):
    assert not h.msgboxes, h.msgboxes
    assert not [t for t in h.texts if t.x + t.est_width > 320 or t.y > 239]


def divisors(n):
    return sorted({k for d in range(1, isqrt(n)+1) if n % d == 0 for k in (d, n//d)})


@lru_cache(None)
def proper(n):
    return sum(divisors(n))-n


def test_one_number():
    for n in [1, 2, 6, 12, 28, 220, 284, 945, 2097152, 33550336, 1000000000]:
        h = lab()
        h.choose(1, 8)
        h.tap(10, 228)
        h.answer([n])
        if n == 1000000000:
            h.tap(170, 228)
        h.press('Esc')
        total = proper(n)
        assert h.call(SRC.stem) == n + total
        assert h.globals_['jpn_PN_Divs'] == divisors(n)
        assert h.globals_['jpn_PN_N'] == n
        assert h.globals_['jpn_PN_Gap'] == total-n
        assert h.globals_['jpn_PN_Sigma'] == total+n
        labels = displayed(h)
        assert f"Exact gap s(n) - n = {total-n:,}" in labels
        assert [v for v in labels if v in ('PERFECT','ABUNDANT','DEFICIENT')][-1] == (
            'DEFICIENT' if total<n else 'ABUNDANT' if total>n else 'PERFECT')
        if n == 2097152:
            assert 'Rounded: s(n)/n = 1.000000   sigma(n)/n = 2.000000' in labels
        if n == 1000000000:
            assert 'Factors of n = 2^9 x 5^9' in labels
            assert any('page 2 of 5' in v for v in labels)
        visible(h)


def check_sieve(h, limit):
    sums = [proper(n) for n in range(1,limit+1)]
    perfect = [n for n,v in enumerate(sums,1) if v==n]
    pairs = [n for n,v in enumerate(sums,1) if v>n and proper(v)==n]
    deficient = sum(v<n for n,v in enumerate(sums,1))
    assert h.globals_['jpn_PN_Max'] == limit
    assert h.globals_['jpn_PN_S'] == sums
    assert h.globals_['jpn_PN_Counts'] == [deficient,len(perfect),limit-deficient-len(perfect)]
    assert h.globals_['jpn_PN_Perfect'] == perfect
    assert h.globals_['jpn_PN_Amicable'] == pairs


def test_ranges_and_trend():
    h = lab()
    h.press('Right','Right','Esc')
    h.call('jpn_PNClassScreen')
    check_sieve(h,10000)
    assert h.globals_['jpn_PN_Counts'] == [7508,4,2488]
    assert h.globals_['jpn_PN_Amicable'] == [220,1184,2620,5020,6232]
    assert any('Odd abundant: 23' in s for s in displayed(h))
    assert any('Mean 1.644' in s for s in displayed(h))
    lines = [v[-5:-1] for k,v in h.log if k=='LINE_P']
    curve = [line for line in lines if line[0]>=6 and line[2]-line[0] in (4,5)]
    assert curve[0][:2] == [6,196]    # x=1 starts with no abundant numbers
    assert curve[-1][2:] == [314,int(196-0.2488/0.4*148)]
    for size, screen, tap in [(100,'PNAmiScreen',12), (220,'PNClassScreen',170),
                              (10,'PNAmiScreen',12)]:
        h.answer([size])
        h.tap(tap,228)
        h.press('Esc')
        h.call('jpn_'+screen)
        check_sieve(h,size)
        if size==220:
            assert h.globals_['jpn_PN_Amicable']==[220]   # 284 is beyond N
    visible(h)


def test_chains():
    for n, result in [(2,[1,0]),(6,[2,1]),(220,[2,2]),(12496,[2,5]),(14316,[2,28]),
                      (276,[3,0]),(138,[4,0]),(6678,[1,0])]:
        h=lab()
        assert h.call('jpn_PNChainRun',n)==result
        chain = [int(v) for v in h.globals_['jpn_PN_Chain']]
        assert chain[0]==n
        assert all(proper(x)==y for x,y in zip(chain,chain[1:]))
        if result[0]==2:
            assert chain[-1]==chain[-1-result[1]]
        if n in (6678,138):
            assert len(chain)==81 and (chain[-1]==1)==(n==6678)
    h=lab()
    h.choose(5,8)
    h.answer([6678])
    h.tap(8,228)
    h.tap(115,228)
    h.press('Right','Right','Esc')
    h.call(SRC.stem)
    assert 'Reaches 1 after 80 steps.' in displayed(h)
    assert '80: 1' in displayed(h)
    visible(h)


def test_odd_search():
    for lo,hi in [(3,5),(1,999),(1,9999),(999901,999999)]:
        h=lab()
        h.answer([lo,hi])
        if hi==999:
            h.tap(62,228)
            h.press('Esc')
        h.press('Esc')
        assert h.call('jpn_PFOddScan')==0
        rows=[[n,proper(n),proper(n)-n] for n in range(lo,hi+1,2)]
        first=min(rows,key=lambda r:abs(r[2]))
        best=min(rows,key=lambda r:Fraction(abs(r[2]),r[0]))
        assert h.globals_['jpn_PFData'].rows==rows
        assert h.globals_['jpn_PN_Near']==[first[0],best[0]]
        for row in (first,best):
            assert f'n = {row[0]:,}    |s(n) - n| = {abs(row[2]):,}' in displayed(h)
        if hi==999:
            assert h.globals_['jpn_PN_N']==315 and h.globals_['jpn_PN_Gap']==-6
        visible(h)
    for vals in ([0,99],[1,1000001],[3,3],[3,1],[1,10001],[2,9],[1,10],[1,3.5]):
        h=lab()
        h.answer(vals)
        assert h.call('jpn_PFOddScan')==0 and len(h.msgboxes)==1
        assert h.globals_['jpn_PN_Near']==[]
    h=lab()
    h.answer(CANCEL)
    assert h.call('jpn_PFOddScan')==0 and not h.msgboxes


def test_menu():
    h=lab()
    h.call('jpn_PNSieve',1000)
    h.choose(1,2,3,4,5,6,7,8)
    h.answer([1,999])
    h.press('Esc','Esc','Right','Esc','Esc','Esc','Esc',*(['Right']*6),'Esc')
    assert h.call(SRC.stem)==56
    assert h.globals_['jpn_PFList']==[[p,2**(p-1)*(2**p-1)] for p in (2,3,5,7,13,17,19)]
    assert h.globals_['jpn_PN_Near']==[1,315]
    assert h.globals_['jpn_PFData'].rows==[[n,proper(n),proper(n)-n] for n in range(1,1000,2)]
    assert 'Two ratios, two types of gap' in displayed(h)
    assert 'No: 23 x 89' in displayed(h)
    visible(h)


if __name__=='__main__':
    test_one_number()
    test_ranges_and_trend()
    test_chains()
    test_odd_search()
    test_menu()
    print('Perfect Number PPL passed: 7 screens, 11 classifications, 4 sieve bounds, 8 chains, 4 odd scans, 8 invalid inputs and Cancel.')
