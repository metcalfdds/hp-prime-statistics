#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_pf_table.py -- writes ProfileLab's table of allele counts (round 33, 29 Nov 2026).

Where the numbers come from.  NIST's data publication "U.S. population data for human identification markers"
(doi:10.18434/t4/1500024), part "Sequence-based U.S. population data for 27 autosomal STR loci", file
NIST1036_auSTR_Seq_SuppTables.xlsx, sheet "S3 - Frequencies" (Gettings, Borsuk, Steffen, Kiesler, and Vallone, 2018,
Forensic Science International: Genetics 37:106-115, doi:10.1016/j.fsigen.2018.07.013).  It counts the alleles of the
1,036 people of NIST's U.S. population samples: 342 African American, 97 Asian, 361 Caucasian, and 236 Hispanic.  The
sheet lists each allele by its sequence; the length-based name that a laboratory reports (9, 9.3, 30.2) is its column
"Allele", and this script adds up the counts of all the sequences that share one length-based name.  Only the 20
CODIS core loci are kept.

Terms of use (https://www.nist.gov/open/license, read 29 Nov 2026): works of NIST employees are not subject to
copyright protection in the United States (17 U.S.C. section 105), and NIST asks that a distribution carry its
statement, which ProfileLab's header does.

The checks made when the table was first built (round 33): the counts added up by length agree with the frequencies
of NIST's earlier length-based typing of the same samples (the 2017 revision, as R's forensicpopdata 1.0.4 package
holds them) at 79 of the 80 pairs of group and locus; the one difference is one African American allele at D5S818,
typed 7 by length and 8 by sequence.  TPOX was typed in 341 of the 342 African American people.

    python3 verify/round33/make_pf_table.py [NIST1036_auSTR_Seq_SuppTables.xlsx]

With the spreadsheet it writes verify/round33/nist1036_codis20_counts.json; without it, it reads that record.  Then it
writes the routine pfTbl into candidates/ProfileLab_beta_ver01.txt between its two marker lines.
"""
import io, os, sys, json, hashlib, collections

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
REC = os.path.join(HERE, 'nist1036_codis20_counts.json')
PROG = os.path.join(REPO, 'candidates', 'ProfileLab_beta_ver01.txt')
URL = ('https://data.nist.gov/od/ds/6998B81EF78777B2E05324570681D4DC1911/Sequence-based%20US%20population%20data'
       '%20for%2027%20autosomal%20STR%20loci/NIST1036_auSTR_Seq_SuppTables.xlsx')
# the 20 CODIS core loci: the 13 of the first core set, then the 7 added in 2017, as the FBI lists them
LOCI = ['CSF1PO', 'FGA', 'TH01', 'TPOX', 'vWA', 'D3S1358', 'D5S818', 'D7S820', 'D8S1179', 'D13S317',
        'D16S539', 'D18S51', 'D21S11', 'D1S1656', 'D2S441', 'D2S1338', 'D10S1248', 'D12S391', 'D19S433', 'D22S1045']
GROUPS = ['AfAm', 'Asian', 'Cauc', 'Hisp']
BEGIN_MARK = '// ---- BEGIN THE TABLE (written by verify/round33/make_pf_table.py; never typed) ----'
END_MARK = '// ---- END THE TABLE ----'


def from_xlsx(path):
    import openpyxl
    raw = open(path, 'rb').read()
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    rows = list(wb['S3 - Frequencies'].iter_rows(values_only=True))
    hdr = rows[2]
    # the counts are the second block of four group columns, after "All"
    cols = {g: [i for i, h in enumerate(hdr) if h == g][1] for g in GROUPS}
    cnt = {l: {g: collections.Counter() for g in GROUPS} for l in LOCI}
    for r in rows[3:]:
        if not r or r[0] is None or r[1] is None: continue
        loc = str(r[0]).strip()
        if loc not in cnt: continue
        a = float(r[1])
        for g in GROUPS:
            v = r[cols[g]]
            if isinstance(v, (int, float)): cnt[loc][g][a] += int(round(v))
    rec = {'source': URL, 'sha256': hashlib.sha256(raw).hexdigest(), 'bytes': len(raw),
           'sheet': 'S3 - Frequencies', 'loci': LOCI, 'groups': GROUPS, 'counts': {}}
    for l in LOCI:
        alle = sorted(set(a for g in GROUPS for a, c in cnt[l][g].items() if c > 0))
        rec['counts'][l] = {'alleles': alle, **{g: [cnt[l][g][a] for a in alle] for g in GROUPS}}
    json.dump(rec, open(REC, 'w'), indent=1)
    return rec


def fmt(a):
    return ('%d' % a) if a == int(a) else ('%g' % a)


def ppl(rec):
    out = [BEGIN_MARK,
           '// The NIST 1036 counts for the 20 CODIS core loci: for locus tbL (1 to 20, in the order of pfLocN), a list',
           '// of five lists: the alleles, then how many times each was counted among the African American, the Asian,',
           '// the Caucasian, and the Hispanic people.  A group\'s total is twice the number of its people typed there.',
           'pfTbl(tbL)',
           'BEGIN',
           '  CASE']
    for i, l in enumerate(LOCI, 1):
        c = rec['counts'][l]
        lists = ['{' + ','.join(fmt(a) for a in c['alleles']) + '}'] + ['{' + ','.join(str(v) for v in c[g]) + '}' for g in GROUPS]
        out.append('    IF tbL == %d THEN RETURN {%s}; END;' % (i, ', '.join(lists)))
    out += ['  END;', '  RETURN {{0}, {0}, {0}, {0}, {0}};', 'END;', '']
    # the loci's names, in the order of pfTbl
    out += ['// The 20 CODIS core loci, in the order of pfTbl.',
            'pfLocs()', 'BEGIN',
            '  RETURN {' + ', '.join('"%s"' % l for l in LOCI) + '};',
            'END;', '']
    # how many people NIST typed in each group: half the largest count of alleles at any locus
    people = [max(sum(rec['counts'][l][g]) for l in LOCI) // 2 for g in GROUPS]
    out += ['// How many people NIST typed in each group: half the largest count of',
            '// alleles at any of the 20 loci.',
            'pfPeople()', 'BEGIN',
            '  RETURN {' + ', '.join(str(p) for p in people) + '};',
            'END;', END_MARK]
    return '\n'.join(out)


def main():
    if len(sys.argv) > 1:
        rec = from_xlsx(sys.argv[1])
        print('read %s (%d bytes, sha256 %s...)' % (os.path.basename(sys.argv[1]), rec['bytes'], rec['sha256'][:16]))
    else:
        rec = json.load(open(REC))
    for l in LOCI:
        c = rec['counts'][l]
        print('%-9s %2d alleles; totals %s' % (l, len(c['alleles']), ', '.join('%s %d' % (g, sum(c[g])) for g in GROUPS)))
    text = ppl(rec)
    src = io.open(PROG, encoding='utf-8').read()
    a = src.index(BEGIN_MARK); b = src.index(END_MARK) + len(END_MARK)
    new = src[:a] + text + src[b:]
    if new != src:
        io.open(PROG, 'w', encoding='utf-8', newline='\n').write(new)
        print('wrote pfTbl into', os.path.relpath(PROG, REPO))
    else:
        print('pfTbl already up to date in', os.path.relpath(PROG, REPO))


if __name__ == '__main__':
    main()
