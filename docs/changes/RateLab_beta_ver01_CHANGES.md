# RateLab beta ver01: a new candidate (5 December 2026)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/RateLab_beta_ver01.txt`, and the zip with its checked file is now `verify/round72/checked/RateLab_beta_ver01_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 11, Section III (research methods), because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. **It has not run on a G1 or a G2 yet**, so the device checklist below is still to be worked through on a calculator. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

*The sixth new program of the plan for the research methods part (*Statisticles III*, plan Draft 4). Roger, 5 December 2026, 20:13: "go ahead and work on the rest of the programs".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

RateLab is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader.

## What it is

Counts and rates. A count says how many crimes there were. A rate says how many crimes there were for each 100,000 people.

- **The five cities.** Five made-up cities, each with its number of people and its number of burglaries in a year. A blue bar shows each city's count, and a magenta bar shows its rate. At the start the order by count is the reverse of the order by rate: Alder has the most burglaries (4,000) and the lowest rate (506), and Maple has the fewest burglaries (130) and the highest rate (1,646).
- **Two sliders**, moved with a finger, set the people (1,000 to 1,000,000) and the burglaries (5 to 5,000) of the city that was tapped. When the people are dragged, the count stays and the rate moves: the count and the rate part ways.
- **Chance**: a second page. Forty made-up towns all have the same true rate, 500. Each dot is a town, placed by its people and its rate. Chance alone puts small towns at the top and at the bottom, and the towns with the highest rate and the lowest rate are marked in red. Two orange curves show how far chance alone usually moves a rate. **New** draws forty new towns.
- **Four help pages**: counts and rates; things to try; chance and small towns, with Wainer (2007); settings, Home, and sources.
- **RT_VALS** in Home: {the city picked, its people, its burglaries, its rate, the city with the most burglaries, the city with the highest rate, the highest and the lowest rate of the 40 towns}.

## The numbers

- Each slider has 61 places. The people are 10^((60 + k) / 20) and the burglaries are 10^((14 + k) / 20), each rounded to two significant digits. The verify script works all 122 values out exactly.
- A town's count of burglaries is a Poisson number whose mean is its people divided by 200. The verify script checks the counts against an exact replica and against SciPy's Poisson chances.
- Over 300 draws of the 40 towns, the town with the highest rate and the town with the lowest rate were both small towns (fewer than 30,000 people) in 297 draws, and 95.4% of all towns were between the two curves.
- A student can set a city of 1,000 people with 5,000 burglaries. The page then says that the city has about as many burglaries as people, or more.

## The sources

- **Wainer, H. (2007).** The most dangerous equation. *American Scientist, 95*, 249–256. I read the article for this program. It reports that the counties of the United States with the lowest rates of kidney cancer, and the counties with the highest rates, are both mostly rural counties with few people. The printed page shows no issue number, so the citation has none (`verify/round53/source_facts_RateLab.json`).
- **Bachman and Schutt (2024)** is the textbook that the plan follows. I did not open it for this program.
- The rate "for each 100,000 people" is the usual form of a crime rate. The program names no agency's statistics, and every city, town, and count is made up.

## Credits

Written new. The helpers are FishLab's, and the normal numbers and the sliders' tracks are ConfoundLab's, each word for word except for the prefix.

## Checks

- **The gate**: PASS (`verify/round53/gate_RateLab_beta_ver01.txt`). `case_scan_v3 --strict`, `fleet_names_v2`, and `screen_text_v1` find nothing.
- **`verify/verify_RateLab_beta_ver01.py`**: 39 checks, 0 failed, with the checked file.
- **The monkey test**: 1,000 runs, 1,000 OK.
- **The Virtual Calculator 2.4.2**: Checked ("No errors in the program") and toured, 19 captures (`verify/round53/vc_record_RateLab.txt`). The five cities at the start are the header's table. Read off the captures by `verify/round53/read_rates.py`, every bar has the length that its number gives, and on four draws of the towns the two red dots are at the people and the rates that the page's two lines name. No fault was found.

## Device checklist

1. Tap each city's row.
2. **Drag People with a finger**, and watch the count stay and the rate move. Drag Burglaries.
3. Reset.
4. Chance; tap New several times, and see where the two red dots are.
5. The four help pages; Quit and the returned line.

## Unresolved

- Not run on a G1 or a G2. Whether a drag feels smooth on a G1 is not known.
- The plan says that the student "drags a city's population and watches its count and its rate part ways". The page of the 40 towns is an addition of mine to the plan.
- The five names (Alder, Birch, Cedar, Elm, Maple) are the names of trees, chosen so that no real city is meant. Towns with these names exist; the title says that the cities are made up.
