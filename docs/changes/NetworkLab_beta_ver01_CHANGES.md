# NetworkLab beta ver01: a new candidate (5 December 2026)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/NetworkLab_beta_ver01.txt`, and the zip with its checked file is now `verify/round72/checked/NetworkLab_beta_ver01_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 11, Section III (research methods), because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. **It has not run on a G1 or a G2 yet**, so the device checklist below is still to be worked through on a calculator. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

*The eighth new program of the plan for the research methods part (*Statisticles III*, plan Draft 4). Roger, 5 December 2026, 20:13: "go ahead and work on the rest of the programs".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

NetworkLab is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader.

## What it is

A small network of people and the ties between them. Each square is a made-up person, and each line is a tie.

- **Who has the most ties?** That person's square is filled blue. At the start it is A, with 5 ties.
- **Who is the go-between?** The go-between is the person who stands between the most pairs of other people. That person's square has a magenta edge. At the start it is G, who has 4 ties and stands between 53% of the pairs of other people. A, with the most ties, stands between 11%.
- **What happens without the go-between?** A line says whether the network falls into separate pieces without that person. At the start it falls into 2 pieces without G.
- **Taps.** A tap on a person picks the person, and a tap on a second person adds a tie between the two, or removes the tie if there was one. A tap on empty space adds a person, up to 12. The soft key Delete takes the picked person out. Start brings the first network back. The menu has "Delete every tie", so that a student can build a network from nothing.
- **Four help pages**: people and ties; the go-between's percent; things to try (a star and a ring); Home and sources.
- **NK_VALS** in Home: {the people, the ties, the first person with the most ties, that person's ties, the first go-between, the go-between's percent, the pieces of the network}.

## The numbers

- The go-between's number is what researchers call betweenness (Freeman, 1977). For each pair of other people, a person's part is the share of the pair's shortest paths that run through the person. The page gives the sum as a percent of the number of pairs of other people.
- The verify script compares every number with NetworkX for 400 random networks of 3 to 12 people. The largest difference in a betweenness was 8.9e-16.
- A percent that ends in exactly one half is rounded up. The program adds a very small number before it rounds, so that the last digits of the sums do not decide the rounding. A first draft did not, and one of the 400 networks then gave a percent that differed by 1 from NetworkX's.
- When several people are level, the page names up to three of them and adds "and others".

## The sources

- **Freeman, L. C. (1977).** A set of measures of centrality based on betweenness. *Sociometry, 40*(1), 35–41.
- **Brandes, U. (2001).** A faster algorithm for betweenness centrality. *Journal of Mathematical Sociology, 25*(2), 163–177. The header names it for the method.
- Both citations are from the list of references of the Wikipedia article "Betweenness centrality". **I did not read either paper.** The routine is checked against NetworkX, and not against Brandes's paper (`verify/round53/source_facts_NetworkLab.json`).
- **Bachman and Schutt (2024)** is the textbook that the plan follows. I did not open it for this program.

## Credits

Written new. The helpers are FishLab's, word for word except for the prefix. NetLab, a candidate for the second volume, is about another kind of network and shares no code with this program.

## Checks

- **The gate**: PASS (`verify/round53/gate_NetworkLab_beta_ver01.txt`). `case_scan_v3 --strict`, `fleet_names_v2`, and `screen_text_v1` find nothing.
- **`verify/verify_NetworkLab_beta_ver01.py`**: 37 checks, 0 failed, with the checked file. The script found two faults in the first draft. A new person could be added when all 12 places were taken, if the count of people had not been worked out again, and the program then stopped with an error; the routine now looks for a free place itself. And the soft key read "Remove", which is 52 pixels wide in a slot of 53; it now reads "Delete", and the menu and the help pages name it so.
- **The monkey test**: 1,000 runs, 1,000 OK.
- **The Virtual Calculator 2.4.2**: Checked ("No errors in the program") and toured, 19 captures (`verify/round53/vc_record_NetworkLab.txt`). Read off the captures by `verify/round53/read_network.py`, the squares that are filled blue and the squares with a magenta edge are the people whom the page's lines name, on 12 pages. No fault was found.

## Device checklist

1. Tap E, then I, and read the four lines. Tap I, then E, to remove the tie again.
2. Tap empty space to add L, and tie L to G.
3. Pick G and tap Delete.
4. Start. Menu, Delete every tie, and build a star and a ring.
5. The four help pages; Quit and the returned line.

## Unresolved

- Not run on a G1 or a G2.
- **The name.** NetworkLab and NetLab are two programs with similar names. NetLab is a candidate for the second volume. Roger may want to rename one of them.
- The plan says "who has the most ties, and who connects two groups". The line about the pieces of the network without the go-between is an addition of mine.
- A person cannot be moved after being placed. A student who wants another place for a person deletes the person and taps again.
