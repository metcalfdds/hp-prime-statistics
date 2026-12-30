# FDAES v3.9d, the version before the candidate

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction, and the decisions are the author's; the reading of the sources, the drafting, and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

**The current version of FDAES is `candidates/FDAES_beta_ver01.txt`** (round 45, 1 December 2026; Roger: "yes please add FDAES"). It is a candidate for the second volume of the Statisticles books, whose Chapter 12 uses it, and its change note is [docs/changes/FDAES_beta_ver01_CHANGES.md](../../docs/changes/FDAES_beta_ver01_CHANGES.md).

This folder keeps FDAES v3.9d (4 November 2026) because `verify/round45/make_fdaes.py` builds beta ver01 from it by exact replacements, and `verify/verify_FDAES_beta_ver01.py` reads the two side by side. Do not load v3.9d onto a calculator beside the candidate: two copies of one program share one pool of routine names (Lessons Learned §5).

| File | What it is |
| --- | --- |
| `FDAES_v3.9d.txt` | FDAES v3.9d, the source of the build |
| `FDAES_v3.9c_CHANGES.md`, `FDAES_v3.9d_CHANGES.md` | the last two versions' change notes |
| `verify_FDAES_v3.9b.py`, `verify_FDAES_v3.9b_output.txt` | v3.9b's verify script and its output (3,212 checks, 0 failures); it reads files on Roger's computer |
| `FDAES_Student_Guide_v1e.md` | the student guide, written for v3.9c (it calls FDAES the Forensic Dental Age Estimation "Suite"; the program says "System") |
