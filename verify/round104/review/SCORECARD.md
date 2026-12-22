# Scorecard for one HP Prime teaching program

Twenty yes-or-no points, four under each heading. Give 1 for yes, 0 for no. No half points. Every answer must rest on
something you can point to in the program's text (a line number) or in the measured numbers you are given.
A "working screen" is any screen that shows results or takes work; menus, forms, help pages and About pages are not.
"Every" means at least nine in ten.

**M. Correct math**
- M1. The numbers the screens quote or compute have a check on record against an independent source (a verify script or a notes file with check values).
- M2. No number, formula or statement on a screen is known to be wrong. (Report anything wrong that you find.)
- M3. A value typed at either end of a stated range is accepted and works.
- M4. A rounded or estimated number is called an estimate, a prediction or "about", or shows its decimals.

**C. Clear screens for an uninterested student**
- C1. An opening page, seen before the first menu or on the first screen, says in plain words what the program is for and what to do first.
- C2. A student on any working screen can reach an explanation of THAT screen with one key or one tap, or by one menu choice that does not leave the screen's work.
- C3. Every working screen has at least one full sentence in plain words saying what the numbers or the picture mean, or what to do next.
- C4. No working screen uses a technical name or symbol that is not explained on that screen or on the help one key away from it.

**S. Speed** (0.17 thousandths of a second a statement on a G1)
- S1. Every job of about 1 second or more shows a message while it runs.
- S2. A key that does nothing on that screen, or a change of view, does not repeat a calculation of 1 second or more.
- S3. At the default settings the first result of every menu item comes in about 15 seconds or less.
- S4. Every number a student types has a largest allowed value, and the form shows it.

**E. Handling errors**
- E1. Every number field refuses a typed list or text without stopping the program (a typed field `{name,[0]}`, or a TYPE test).
- E2. Every refusal says in words which values are allowed.
- E3. A key or finger left over from a menu, form or message box cannot act on the next screen (keys and touch are emptied after each).
- E4. None of its routine names is used by another program that can sit on the same calculator (tools/fleet_names_v2.py: no COLLISION line).

**T. Matching style**
- T1. It has the same parts as the 64 main programs: an opening page or first screen, working screens, a menu, help pages, a way to quit, and its sources named.
- T2. Its soft keys are drawn by DRAWMENU, with the menu key at the right end.
- T3. The file's first line is the `#pragma mode(...)` line, the main routine sets Home's four settings, and the header has the license, the disclaimer and the note on AI help.
- T4. Its screens keep the wording rules: "probability" and "proportion", never "chance" or "share" for them; commas in big numbers; its version shown on a page.
