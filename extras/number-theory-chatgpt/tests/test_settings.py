"""Exercise all eight entry points with nonstandard Home preferences in the PC harness."""
from pathlib import Path
from ppl_run_v3e import Harness, KEY, CANCEL
import prime_facts_v1
prime_facts_v1.apply()

BASE=Path(__file__).resolve().parents[1]
PREF={'HSeparator':1.0,'HFormat':2.0,'HAngle':1.0,'Entry':1.0}
CASES={
    'Collatz':([1,1,8],[27]),'Riemann':([1,5],[.5,14.134725]),
    'Goldbach':([1,3],[100]),'Euclid':([1,3],[240,46]),
    'Perfect':([1,4],[28]),'Prime':([],[100]),'TwinPrime':([],[100]),'Elliptic':([],[97,2,3])
}

def test_settings():
    for name,(choices,fields) in CASES.items():
        lab=name+'Lab_ChatGPT'
        for mode in ('normal','cancel','invalid'):
            h=Harness(str(BASE/(lab+'.txt')),strict=True,idle_key=KEY['Enter'])
            h.globals_.update(PREF)
            h.app_angle='deg'
            if mode=='cancel':
                if choices: h.choose(0)
                else:h.answer(CANCEL)
            else:
                if choices:
                    if mode=='invalid' and name=='Collatz': h.choose(1,8)
                    else:h.choose(*choices)
                h.answer(fields if mode=='normal' else [-1]*len(fields))
            result=h.call(lab)
            assert all(h.globals_[k]==v for k,v in PREF.items()),(name,mode)
            messages=[b.text for b in h.msgboxes]
            assert not any('stopped on' in x for x in messages),(name,mode,messages)
            if mode=='normal':
                assert h.pages and not messages,(name,mode,messages)
                if name=='Riemann':
                    assert h.pages[-1].has('Imaginary part (t): 14.134725')
                    assert any(s.replace('ᴇ','E')=='|zeta|: 1.12418E-7' for s in h.pages[-1].lines())
                if name=='Elliptic':assert result==[97,2,3,100,-2]
            if mode=='invalid':assert messages,(name,mode)
            print(lab,mode,'ok')
def test_list_limit():
    for name,fn in [('Goldbach','ntgbGBSieve'),('Prime','ntprPLSieve'),('TwinPrime','nttwTPSieve')]:
        h=Harness(str(BASE/(name+'Lab_ChatGPT.txt')),strict=True)
        assert len(h.call(fn,10002)) == 1229
        assert len(h.call(fn,50000)) == 5133
        print(name, 'segmented sieve in the device model ok')


if __name__=='__main__':
    test_settings()
    test_list_limit()
