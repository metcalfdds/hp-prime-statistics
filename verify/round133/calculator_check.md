# Round 133 on the calculator

## Seen on the Virtual Calculator, 23 December 2026

Each program was put alone on a factory-clean Virtual Calculator, so that no program met the variables of another. `calculator.json` has one line for each program, and `verify/standard/RESULTS.md` shows it.

**All 100 programs: Check, the first page, and the page after it.** Check says "No errors in the program" for every one of the 100 (the box with the verdict is the same picture, dot for dot, in all of them). Each program was then started from the Program Catalog. The first page was read, a key was pressed, and the page after it was read. On every first page all the words can be read, and no text is cut off or lies on other text. The page after it is the program's usual first working page or menu.

- The 12 programs with a page of their own at the start show "<Name>: try this first" and under it "Any key or tap = start". FDAES shows its opening page first, and then that page. Norm3, started from the Catalog, asks for its three numbers first, as it always did. EpiStats has two programs in one file, so the Catalog asks which of the two to run.
- ChatGPT's seven labs show their page with "Press a key to start", and the six combined labs with a Start key.
- **One fault was found and mended.** On MandelLab's opening page the three lines of the first activity ended right on top of the green line under them. The green lines now stand 22 dots lower. The program was built again and seen again: each line stands clear of the next.
- GaltonBoard and NormExplorer were seen twice, because a version label in a comment of their Python part was put back between the two passes. Nothing on the screen differs.

**The new first page of Help, in 43 programs.** Help was opened in CoinLab, CorrLab, DiceLab, FishLab, MontyLab, TankLab, CheckLab, ConfoundLab, DesignChooser, GraphLab, HotSpotLab, MeasureLab, NetworkLab, RateLab, RRLab, RTMLab, SeriesLab, IDLab, LineupLab, NetLab, Blackjack, ChaosLab, FieldLab, LorenzLab, MandelLab, SpatterLab and TrussLab (the Help key of the working page), and in AnovaLab, Sudoku, DataLoad, ResampLab, SampDist, SampleLab, StatDist, TestChooser, TTestLabG, AgreeLab, RiskLab, SurvLab, TTestLab, BurrLab, TrendTest and StudRange (Help in the menu).

- In all 43 the page "Help: reading the result" shows ChatGPT's paragraph in full. Its last line, "Any key or tap = Help pages, Esc = back", stands clear above the lower edge. DataLoad, ResampLab, StatDist, TTestLab and TTestLabG say only "Any key or tap = Help pages", because their own Help pages have no Esc.
- A key then shows the program's old first Help page, in all 43.
- **IDLab and LineupLab:** the Help key of the chart opens Help at the page for that chart (page 3 of 12, page 4 of 9), as it did before, so the new page does not show there. Menu, Help opens Help at page 1, and the new page shows. This is item 6 of the README.
- Esc on the new page goes back to the page that Help was opened from (tried in CoinLab).
- A tap leaves a first page as a key does (tried in CoinLab).

**The other kinds of program.**

- **ChatGPT's labs** (GoldbachLab_ChatGPT, PrimeLab_ChatGPT): the page after the first result shows, with "Press a key to go on". In GoldbachLab the first result was for 100, the number the form offers; the page speaks of 10 and is titled "For the even number 10".
- **Claude's labs** (PrimeRaceLab_Claude): The Race Mod 4, then Help: the new page with a Next key, and after it the lab's own Help page.
- **The combined labs** (CollatzLab_Combined): About and examples opens "About: reading the result", and Next leads to "About the Conjecture (1 of 8)".
- **TouchKit v4:** the page at the start, the bars, and after Quit the page "TouchKit: reading the result"; then the text it returns.
- **HelloDice v2:** the first message box, the chart, the two other message boxes, and the list it returns. Each box shows all its lines.
- **FinanceLab:** the opening page, "FinanceLab: try this first", the menu, and the Classic 12C page with its new top line, "Choose the missing loan value. Tap Solve." Help, Classic 12C: pages 1 to 4 of 6 were read. They hold ChatGPT's paragraphs and the lines that were kept, and nothing is cut off.
- **Norm3:** `Norm3(100,15,115)` typed in Home draws the curve at once, with no page before it.

**Not seen on the calculator:** the new page of Help, of About or after the result in the other 50 programs. `verify/standard/tests/test_FirstRun.py` draws and measures it for all 100 in the PC runner. No program was tried on a G1 or a G2, and no time was measured.

## For a G1 or a G2

Put a program's `.txt` into the calculator, press Check, and run it.

1. The first screen names one thing to try. Can all of it be read? Press a key, and in a second run tap the screen: both lead on.
2. Do what the screen says. Are the keys and menu items that it names there under those names?
3. Open Help where it starts at page 1 (in most programs the Help key; in IDLab and LineupLab Menu, Help). The first page is "Help: reading the result". Can its last line be read? A key shows the old first Help page. Esc on the new page goes back.
4. One of ChatGPT's labs: after the first result a page says how to read it, once in a session.
5. `Norm3(100,15,115)` in Home: the curve, with no page before it.
6. HelloDice v2 (`templates/HelloDice_v2.txt`): three message boxes, each with all its words. HelloDice v1 is the listing of the book's Appendix F and is unchanged.
7. On a G1, note how long a first page takes to show. The new pages draw only text, so they should show at once; this was not measured.
