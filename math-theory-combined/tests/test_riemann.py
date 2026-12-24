"""Recheck the combined Riemann program using the repository's desktop PPL harness."""
from math import pi
from pathlib import Path
import json
import prime_facts_v1
from ppl_run_v3e import Harness, KEY, CANCEL
from first_pages_off import Harness      # round 133: the two new pages off (test_first_pages.py runs them on)

prime_facts_v1.apply()
ROOT = Path(__file__).resolve().parents[1]
PROGRAM = ROOT / 'programs' / 'RiemannLab_Combined.txt'
WIDTHS = ROOT.parent / 'verify/round11/glyph_widths_vc.json'


def check_widths(h):
    if not WIDTHS.exists():
        return
    widths = json.loads(WIDTHS.read_text())
    for screen in h.screens:
        for t in screen.texts:
            width = sum(widths.get(str(ord(ch)), [8,9,10])[int(t.font)-1] for ch in t.text)
            assert t.x >= 0 and t.x + width <= 320, (t.text, t.x + width)
            assert 0 <= t.y <= 230


def run(option, answers=(), keys=(), mode='deg'):
    h = Harness(str(PROGRAM), strict=True, stale_keys=True, angle='grad')
    h.app_angle = mode
    settings = {'HSeparator': 1.0, 'HFormat': 1.0, 'HAngle': 2.0, 'Entry': 1.0}
    h.globals_.update(settings)
    h.choose(option)
    if option not in [0, 9]:
        h.choose(9)
    for answer in answers:
        h.answer(answer)
    for key in keys:
        if isinstance(key, str):
            h.press(KEY[key])
        else:
            h.tap(20+53*(key-1), 226)
    result = h.call('RiemannLab_Combined')
    assert result == 1, (option, h.error, h.messages if hasattr(h, 'messages') else h.screens)
    assert all(h.globals_[k] == v for k, v in settings.items())
    assert not h.cut_titles
    check_widths(h)
    return h


def test_riemann():
    run(0)
    run(9)
    for angle in ('rad', 'deg', 'grad'):
        h = run(1, [[.5,14.134725]], ['Enter'], angle)
        pt = h.globals_['jrl_RL_Point']
        assert len(pt)==7 and pt[:2]==[.5,14.134725]
        assert h.pages[-1].has('Imaginary part (t): 14.134725')
        assert h.pages[-1].has('Absolute difference')
        assert abs(pt[4]-1.12418e-7)<1e-11 and abs(pt[5]-2.59968e-6)<1e-11
        assert pt[6]==abs(pt[4]-pt[5])
        heights = h.call('jrl_RLScan',10,50)
        assert len(heights)==10
        print(angle, 'cross-check magnitudes, absolute difference',pt[4:], flush=True)
    h = run(1, [[2,0]], ['Enter'])
    pt = h.globals_['jrl_RL_Point']
    assert len(pt)==5 and abs(pt[2]-pi**2/6)<1e-11
    assert run(1, [[1,0]]).globals_['jrl_RL_Point']==[]
    h = run(5, [[100],[300]],[1,'Esc',2,'Esc',4,3,'Esc','Esc'])
    assert any(s.has('Candidates from 10 to 100: 29') for s in h.screens)
    assert any(s.has('137 gaps.') for s in h.screens)
    assert any(s.has('Close counts cannot rule out missed zeros.') for s in h.screens)
    full = ['jrl_RL_T','jrl_RL_Zeros','jrl_RL_Gaps']
    saved = [h.globals_[key] for key in full]
    assert saved[0]==300 and len(saved[1])==138 and len(saved[2])==137
    assert abs(sum(saved[2])/137-1.001)<.001
    h.choose(2); h.choose(9); h.press(KEY['Esc'])
    assert h.call('RiemannLab_Combined') == 1
    assert [h.globals_[k] for k in full]==saved
    assert len(h.globals_['jrl_RL_Window'][2])==10
    h = run(2, [[10,11]],[4,4,1,'Esc'])
    assert any(s.has('Spiral:') for s in h.screens)
    assert h.globals_['jrl_RL_Window']==[10,11,[]]
    assert run(2,[[10,10.999]],[1,'Esc']).globals_['jrl_RL_Window'][:2]==[10,50]
    assert run(5,[CANCEL]).globals_['jrl_RL_Zeros']==[]
    print('Riemann-Siegel, 29 to 100, 138 to 300, 137 gaps, window and spiral passed',flush=True)
    h = run(3, [[.5,14.134724,14.134726]], ['Enter'])
    assert h.globals_['jrl_RL_Sigma']==.5
    mat=h.globals_['jrl_RLData'].rows
    assert len(mat)==201 and abs(mat[100][3]-1.12418e-7)<1e-11
    assert h.pages[-1].has('From 14.134724') and h.pages[-1].has('To 14.134726')
    h = run(4, [[14.134724,14.134726]], ['Enter'])
    mat=h.globals_['jrl_RLCompareData'].rows
    assert len(mat)==201 and mat[100][1]>.17 and mat[100][2]<1.13e-7 and mat[100][3]>.14
    h = run(6, [], ['Enter'])
    eta=h.globals_['jrl_RLMinima']
    assert len(eta)==10
    assert max(abs(a[0]-b) for a,b in zip(eta,saved[1][:10]))<4e-6
    print('Eta point, single plot, three-line matrix and 10 near-zero candidates passed',flush=True)
    h = run(7, [[1000]], [4,'Esc',1,2,2,'Esc'])
    a=h.globals_['jrl_RL_Prime']
    assert a[:3]==[1000,0,168] and abs(a[3]-177.61)<.01 and abs(a[4]-168.36)<.01 and a[4]==a[5]
    for mode in ['rad','deg']:
        h = run(7,[],['Esc'],mode)
        a=h.globals_['jrl_RL_Prime']
        assert a[:3]==[100,10,25] and abs(a[5]-24.951375)<1e-5
    h = run(8, [], ['Right']*5+['Esc'])
    assert any(s.has('Compare both methods') for s in h.screens)
    print('Prime counts 25 and 168, corrected estimates, table, six explanation pages and preferences passed')


if __name__=='__main__':
    test_riemann()

