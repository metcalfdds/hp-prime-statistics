# Round 108: one disclaimer in all five parts of CipherLab

21 December 2026. Roger asked for "a disclaimer that the techniques demonstrated are well-known existing methods that are
taught in many cryptography books". Every part had a page "A Fair Warning", but each said it in its own way, and Parts 4
and 5 did not mention books at all. Now the warning begins with one sentence, the same everywhere:

> The techniques demonstrated here are well-known, existing methods that are taught in many cryptography books.

It stands first on the page "A Fair Warning" of the five programs (the second About page), in the section "A fair warning"
of the five notes files, in the box "A fair warning" at the top of the five web pages, and in `cipherlab/README.md`.

The page of the calculator holds eleven lines, so each part's own text is a little shorter. What it says is still there:
how old the methods are, that no password is guessed, to lock only one's own messages, and to use tested software for a
real secret. One statement was put right on the way: Part 1 said that all its codes were broken "in the open", which is
not true of Enigma.

| Program | Version | Check | The page |
|---|---|---|---|
| CipherLab1_Claude | 1.03 (was 1.02) | No errors in the program | eleven lines, whole |
| CipherLab2_Claude | 1.05 (was 1.04) | No errors in the program | eleven lines, whole |
| CipherLab3_Claude | 1.02 (was 1.01) | No errors in the program | eleven lines, whole |
| CipherLab4_Claude | 1.03 (was 1.02) | No errors in the program | eleven lines, whole |
| CipherLab5_Claude | 1.02 (was 1.01) | No errors in the program | eleven lines, whole |

- **Nothing else changed in the programs.** `words_only.py` compares each with the one before: only the version line at
  its head and this page differ (`words_only_output.txt`).
- **On the Virtual Calculator:** each program was Checked, the calculator was closed before anything ran, and the files it
  had written were collected (`checked/`). Then each was started and its first three About pages were looked at. The
  pictures of the Check and of the warning are in `vc/`.
- **`CipherLab_hpprgm.zip`** holds the five checked files. `make_zip.py` wrote it, after comparing each file with its
  `.txt` (`make_zip_output.txt`).
- **The web pages** were checked with the scripts of round 106: axe-core finds nothing in 110 runs,
  nothing runs off a phone's screen, an older browser shows every page as a new one does, the Tab key reaches every
  control, every label fits, and a walk through all pages, before and after, shows no difference but the changed words
  (`pages_*_output.txt`).
- Parts 3 to 5 are built from templates that are not in this repository. The same change in the templates gives these
  programs, character for character.

Not tried: a real G1 or G2. The Prime Loader does not carry CipherLab, so it needs no new version for this.