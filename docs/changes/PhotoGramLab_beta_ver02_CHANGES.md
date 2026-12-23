# PhotoGramLab beta ver02: the scene map (23 December 2026)

*Round 132. Roger, 23 December 2026: "yes, add the scene-mapping page to PhotoGramLab".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the idea, the direction and the decisions are the author's; the program, the reading of the sources and the checks were done with Claude (Anthropic).*

PhotoGramLab is still a candidate (`candidates/README.md`). It is not one of the 64 *Statisticles*, it is in no starter pack and in no Sample of the Prime Loader, and it is not on the website. What the photo pages do is in [the first version's note](PhotoGramLab_beta_ver01_CHANGES.md). They have not changed.

## What is new

**Menu, Scene map.** The first version asks how tall somebody was. The new page asks where things were. It shows a scene from above, drawn to scale, with two fixed points A and B, such as the corners of a wall, and up to six numbered markers. Each marker is measured in one of the two ways that crime scene sketches use:

| Method | What is read | The place |
|---|---|---|
| **Baseline** | how far along the tape from A to B, and how far off it at a right angle | the two readings themselves |
| **Triangulation** | the distance *a* from A and the distance *b* from B | along = (*a*² − *b*² + *L*²)/(2*L*), off = (*a*² − along²)^0.5, where *L* is A to B |

A finger drags a marker, and the readings, the place and the margins follow at once. The arrow keys move it by one pixel. The keys 1 to 6 pick a marker.

| Key or menu item | What it does |
|---|---|
| **Next** | goes to the next marker |
| **Type** | takes the two readings from the student's own tapes, to 0.1 cm |
| **Math** | shows every step for the marker, the map's pixels, and what the SD of each reading does to the place |
| **Measure it the other way** | gives the readings that the other method would have for the same place, so that the two margins can be compared |
| **Distance to another marker** | works the distance out from the map, with its margin. **Tape** compares it with a distance that was measured directly, and says when a swapped digit or a wrong marker is likely |
| **Measure it 500 times** | repeats the measuring with new random errors, draws a dot for each, and counts how many fall inside the ellipse |
| **Plot one yourself** | gives two readings in cm. The student divides by the scale and puts a cross on the map. **Guide** draws the two lines, or the two arcs, that cross there. **Check** gives the miss in pixels and in cm |
| **Add a marker**, **Take this marker out**, **A to B, and the SDs**, **Start over** | build the student's own scene, or bring the made-up one back |

**How sure is a place?** The box at the right shows an ellipse that holds the right place about 95% of the time. It reaches 2.45 SDs and not 1.96, because two numbers must be right at once. The page shows two things that a class can find by dragging:

- Far off a baseline, a small lean of the right angle moves a marker a long way. At 1.6 m off, an SD of 2 degrees gives a margin of 11 cm along the tape.
- Two tapes that cross nearly flat give a poor place. Near 90 degrees is best.

**Smaller changes.** Four more help pages (14 in all). `PG_MAP` in Home holds, for each marker, along, off, and their two SDs. The menu has room for eight items, so Quit moved into **Settings and Quit**. Esc on the main page still quits.

## What is a choice and not a measurement

- **The SDs at the start**, 1 cm for a tape reading and 2 degrees for a right angle by eye, are choices. The help says so, and **A to B, and the SDs** changes them. No source was found that measured them. For comparison, the NFSTC's guide asks for readings to within 1/4 inch.
- **The four things of the scene** are made up.
- **The margins cover small random errors.** They do not cover swapped digits or a wrong marker. The help says so.
- **Where the formula fails, there is no margin.** When a place does not move in a straight line over one SD, the page says "No margin here", and gives the reason. That happens when two tapes cross too flat, or when a marker is too far off a baseline for a right angle by eye. The distance between two markers has the same kind of limit.
- **All markers must be on one known side** of the line from A to B. Two tapes also meet at a second place on the other side, and the numbers cannot tell which one is right.
- **A finished diagram needs more** than this map: a legend, a key, which way it faces, and how things were measured.

## The sources

Each was read itself (`verify/round132/source_facts.json`).

- Organization of Scientific Area Committees for Forensic Science. *Standard for Diagramming Scenes*, OSAC 2023-N-0003, version 2.1 (May 2025). It is a proposed standard. Its two worked figures, on pages 9 and 10, are test cases here. It leaves the uncertainty of measurements out of its scope, so the margins and the ellipse are this program's own.
- National Forensic Science Technology Center (2013). *Crime Scene Investigation: A Guide for Law Enforcement*, chapter 3.
- JCGM 102:2011. *Evaluation of measurement data: Supplement 2 to the GUM*. The margin of two numbers that are found together (equation 3), and 2.45 SDs for 95%.

## Checks

- **The gate**: PASS (`verify/round132/gate_output.txt`). The case scan found nothing, and the names of its 136 routines clash with no other program's.
- **`verify/verify_PhotoGramLab_beta_ver02.py`**: 108 checks, 0 failed. 72 of them are the first version's, run again; 36 are for the map. The two worked figures of the OSAC standard come out right. In 500 random cases the place agrees with the point where two circles meet. The effect of each reading agrees with derivatives worked out on paper.
- **Is 95% really 95%?** For 600 random markers, near and far, the measuring was repeated 200,000 times each. Where the program gives a margin, the ellipse holds the right place 93.3% to 95.4% of the time, and the margin of a distance holds the right distance 94.0% to 95.7% of the time (79 pairs). A wider run of 210 other pairs, outside the script, gave 91.8% to 96.7%. The ends of that range are margins of a few millimeters, which the page rounds to 0.1 cm.
- **The four-point standard**, `verify/standard/tests/test_PhotoGramLab.py`: 232 checks, 0 failed, in the second runner. It works the pages out again from the numbers that they show.
- **The monkey test**: 1,000 runs, 1,000 OK.
- **The Virtual Calculator**: Check says "No errors in the program". Every page of the map and the six help pages from 9 to 14 were seen on its screen, and a marker was filmed while a finger dragged it (`verify/round132/calculator_check.md`).
- **Time**: by a count of its statements, the 500 repeats take about 5 seconds on a G1, the guide's two arcs about half a second, and any other page of the map 0.3 second or less. No calculator has timed it yet.

It has not been run on a G1, a G2, an iPhone or an iPad.

## Faults that the checks found, mended before this version

Each has a saved test.

1. **An ellipse that promised too much.** For a marker far away and off to one side, the ellipse is long and thin, and the page said 95% where the right place was inside only 77% to 85% of the time, and 69% in the worst case found. The page now judges the ellipse by its thin side, and gives no margin there.
2. **A distance that promised too much.** Two markers one behind the other, measured from a baseline, move sideways when the right angle leans. The formula does not see that. In the worst case found, a "95%" margin held the right distance 31% of the time. The page now gives no margin there.
3. **An arrow key that did nothing.** Near the line from A to B, a step of one pixel was lost when the tapes were rounded to a whole cm. The arrows now read the tapes to 0.1 cm.
4. **Lines cut off at the largest numbers** on the pages Math and Distance. They are shorter now, and the longest tape is 10,000 cm.
5. **The letters A and B on top of each other** when a marker is very far away. The map then writes "A, B".
6. **"1 degrees"** is now "1 degree".
