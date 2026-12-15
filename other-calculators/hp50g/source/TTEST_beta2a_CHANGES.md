# TTEST beta 2a: changes from beta 2 (3 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

## The one change

**The clock no longer draws over the pictures.** Roger keeps the 50g's clock display turned on. The calculator redraws the clock once a minute in the top right corner of the screen, even while a program shows a picture, so the time was printed on top of the program's picture and text pages.

The program now clears flag -40 (the "show the clock" setting) at the start, beside the other settings it changes. At the end, the program puts back every setting that it saved with RCLF (with STOF), so the clock comes back on by itself when the program ends, and also when it ends with an error. A 48G uses the same flag number, so the change works there too.

## How it was checked (50g emulator, clock turned on)

- The old version: after a minute on the picture, the time "01 15 DEC:03" appeared in the top right corner, over the picture.
- The new version: the picture stayed clean for more than a minute, and after EXIT the clock was back on the stack screen.
- Each program was run once to its last page; no errors. The compiled program is 13 bytes longer than before.

One small thing remains: the first choose box still shows the time that was on the stack screen just before the program started, because the calculator does not redraw that top line. The time there does not change while the program runs.

## Files

- `TTEST_beta2a.txt`: the program text.
- `50g_files/TTEST`: the compiled program for the SD card.
