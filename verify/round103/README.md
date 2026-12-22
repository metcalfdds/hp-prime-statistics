# Round 103: one heading plan for the Lab web pages (21 Dec 2026)

Roger, 21 Dec 2026: "the headings need to be H1 level for Pressbooks, so keep
everything consistent and uniform --use H1 headings for chapter titles, all
Statisticles have the same sections, very clear plain explicit instructions for
uninterested students, consistent tone and style". He approved this plan the
same day.

Every web page of the 12 Math Labs (`math-theory-claude/*_web.html`) and the 5
CipherLab parts (`cipherlab/CipherLab1-4_Claude_web.html`, `cipherlab/index.html`)
now has:

- H1: "Name: subtitle", one to a page.
- H2, in this order: What it does, When you would use it, What goes in, What
  comes out, What the results mean, Try this, Background, On the HP Prime,
  References.
- H3 only inside an H2: each tool under Try this, with numbered steps of one
  action each; each old About panel under Background. No H4, and no skipped
  level. A heading inside a tool became a caption (`<p class="subhead">`), and
  every CSS rule on h3 was copied to `.subhead`, so it looks as before.

`run.py NAME ...` rebuilds a page from its file on `main` (run it on a clean
copy) with `engine.py` and the settings in `cfg/NAME.py`. It stops unless the
headings come in the order above, no id is lost or doubled, every `$('id')` of
the script still has its element, and every `#link` has its target. The
programs, their notes and the zips did not change.

Built on main after #122, so the pages keep round 102's colours, contrast and phone fixes. The new titles of
LogicLab, PvsNPLab and the five CipherLab pages start with the Lab's name and a colon, a long word that cannot
break, so they take round 102's phone rule for the title (`verify/round102/phone_fix.py`): the font shrinks to fit
the window, and `overflow-wrap: break-word` catches the rest. Their K (title width per pixel of font size) was not
measured in a browser here: 10.56 for "CipherLabN_Claude:" and 9.63 for "PvsNPLab_Claude:" were set from the
measured names of the same length, with room to spare, and LogicLab's 8.60 became 8.90 for its colon.
