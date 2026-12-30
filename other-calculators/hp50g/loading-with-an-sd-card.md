# Putting the *Statisticles* on an HP 50g with an SD card (version 6, 24 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction, and the decisions are the author's; the reading of the sources, the drafting, and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

These steps copy a *Statisticle* program from a Windows computer to an HP 50g, using the 50g's SD card slot. They also work on an HP 49g+. You do not need a USB cable, HP's Connectivity Kit, or any driver.

The example program is **NormExp**, the normal-curve explorer. The steps are the same for every *Statisticle*: only the file name changes. These are the files so far, in the folder `programs`:

| File | What the program does | Size |
|---|---|---|
| NORMEXP | Shades an area under a normal (bell-shaped) curve | about 6 KB |
| TTEST | t test from a sample's mean, SD, and size: draws the t curve and states the decision | about 10 KB |
| CHITAB | Chi-square test for a table with 2 rows and 2 columns, with bars for the two rows | about 8 KB |
| BAYES | Tree of people for a test result: how likely a positive result is to be right | about 7 KB |
| STATDIST | Probabilities, percentiles, mean, and SD for 27 distributions, with a small picture | about 31 KB |
| PCTILE | One percentile of a list of numbers by the nine definitions that statistics programs use, side by side (new on 24 December 2026; not yet copied from a real card) | about 10 KB |

Several files can go on the card at once, and each can be copied into the calculator the same way. **When the calculator already has an older version of a program**, remove the older one before you copy the new one. In RPN mode: press VAR; press the apostrophe key (') and then the program's soft key, which types its name between quote marks (for example 'TTEST'); press ENTER. Then press ALPHA twice, type PURGE, press ALPHA once more, and press ENTER. The old program's soft key is gone from the VAR menu, and the new version can be copied in as described below.

The pictures below were made on 24 December 2026 with NormExp beta 3b, the version that is in this folder now. Its file, NORMEXP, is 5,828 bytes.

**How these steps were checked:** every calculator step below was done on an emulated HP 50g (Emu48+ 1.68 with HP's ROM 2.10) with an emulated SD card, and the pictures are from that emulator. An emulator is a computer program that runs the calculator's own built-in software, so the screens are the screens of the calculator. The steps were first done on 2 December 2026, and they were done again on 24 December 2026 with the NORMEXP file of that day, which is when the pictures were made. After the copy, the program in the calculator's memory was compared with the file, and the two are the same, byte for byte. Roger did the same steps on his own HP 50g on 3 December 2026, with the NORMEXP, TTEST, CHITAB, and BAYES of that day on one card, and all four programs ran. PCTILE, added on 24 December 2026, has so far only been sent straight into the emulated calculator's memory and run there; it has not yet been copied from a card.

## What you need

- An HP 50g or HP 49g+.
- **An ordinary SD card of 2 GB or less.** The 50g cannot read the larger "SDHC" cards (4 GB and up) that most stores sell today. Look for "SD" on the card, not "SDHC" or "SDXC". The full-size card works best; a microSD card in an adapter sometimes does not work.
- A card reader on the computer (many laptops have a slot for full-size SD cards).
- The program file, **NORMEXP** (no extension, about 6 KB).

**The card's format:** the card should be formatted as **FAT** (also called FAT16), which most 2 GB and smaller cards already are. FAT32 also works, but the 50g then pauses for about 2 seconds every time it is turned on.

## Part 1: on the Windows computer

1. Put the SD card in the computer's card reader.
2. Open **File Explorer**. The card shows up as a removable drive, for example "SD card (E:)".
3. Copy the file **NORMEXP** onto the card. Put it at the top level of the card, not inside a folder. (Drag it from its folder onto the card's drive in File Explorer, or right-click it, choose Copy, then right-click on the card and choose Paste.)
4. Before you take the card out, right-click the card's drive in File Explorer and choose **Eject**. Wait for Windows to say that it is safe to remove the card.

Keep the name **NORMEXP** exactly as it is. The 50g uses the file's name as the program's name, and it only reads short names: up to 8 letters, with no spaces.

## Part 2: on the HP 50g

5. **Turn the calculator off**, then push the card into the SD slot until it clicks. (To take a card out later, turn the calculator off first, then press the card in gently and let it spring out.)

6. **Turn the calculator on** and open the File Manager: press the **left-shift key** (the key with the white arrow, at the left edge of the keyboard), then press **APPS**. The word FILES is printed above the APPS key.

   The File Manager lists the calculator's memory areas. The SD card is **3:SD**. HOME, where your own programs and variables live, is highlighted.

   ![The File Manager, with HOME highlighted](images/1_file_manager.png)

7. Press the **up arrow** once, so that **3:SD** is highlighted, then press **OK** (the F6 key, under the word OK).

   ![The File Manager, with 3:SD highlighted](images/2_sd_highlighted.png)

8. The screen now lists what is on the card. **NORMEXP** is shown as a PROG (a program), and it is already highlighted. The number at the right end of its line, 5828, is the size of the file in bytes. A later version of the program will show a different number. Press **COPY** (the F2 key).

   ![The card's contents: NORMEXP, a program of 5,828 bytes](images/3_card_contents.png)

9. The calculator asks where to copy the program: **PICK DESTINATION**.

   ![Pick destination, with 3:SD highlighted](images/4_pick_destination.png)

   Press the **down arrow** once, so that **Home** is highlighted, then press **OK** (F6).

   ![Pick destination, with Home highlighted](images/5_home_highlighted.png)

   The calculator copies the program and goes back to the list of what is on the card.

10. Press **ON** to leave the File Manager. (If the File Manager is still on the screen, press ON once more. An extra press of ON does no harm.) Then press **VAR**. The program now has a soft key at the bottom of the screen; on a 50g its name is cut short to **NORME**.

    ![The VAR menu, with NORME as the first soft key](images/6_var_menu.png)

11. **Run the program:**
    - In **RPN mode**, press the **NORME** soft key.
    - In **Algebraic mode** (the 50g's mode when it comes from the factory, shown by ALG at the top of the screen), press the **NORME** soft key, then press **ENTER**.

    NormExp starts by asking which area under the curve you want.

    ![NormExp's first screen: the menu "Which area?" with Left tail, Right tail, and Between a and b](images/7_which_area.png)

12. **Try an example:** the chance that a value is above 130, when the mean is 100 and the SD (the standard deviation) is 15.
    - Press the **down arrow** once, so that **Right tail** is highlighted, and press **ENTER**. NormExp asks for three numbers.
    - Type **100** and press **ENTER**. This is the mean.
    - Type **15** and press **ENTER**. This is the SD.
    - Type **130** and press **ENTER**. This is the cut-off value, which the form calls a.

    ![NormExp's form with the three numbers typed in: Mean 100, SD 15, a 130](images/8_the_numbers.png)

    - Press **ENTER** once more (or **OK**, the F6 key). NormExp draws the curve and shades the area to the right of 130.

    ![NormExp's picture: P(X > 130) = 0.0228 for a mean of 100 and an SD of 15](images/9_normexp_result.png)

    The top of the screen gives the answer: P(X > 130) = 0.0228, which is 2.28%, and z = 2, because 130 is 2 SDs above the mean. Press **MENU** (the F1 key) to change the numbers or to choose another area, or **EXIT** (the F6 key) to end the program.

The program is now in the calculator's memory, so the card can be taken out. The copy on the card stays there as a backup.

## If something goes wrong

- **The File Manager does not show 3:SD.** The calculator did not find the card. Turn the calculator off, take the card out and put it back in until it clicks, and turn the calculator on again. If 3:SD still does not show, the card may be an SDHC card (larger than 2 GB) or may be in a format the 50g cannot read.
- **NORMEXP is not on the card's list.** It may be inside a folder on the card. Put it at the top level of the card (step 3).
- **The name on the 50g looks different.** The file was probably renamed on the computer, for example to NORMEXP.HP or NORMEXP (1). Rename it on the computer to exactly NORMEXP and copy it again.

## Sources for the card details

- HP 50g *Getting Started* guide, troubleshooting table: the calculator accepts SD cards smaller than 2 GB; larger (SDHC) cards do not work; FAT is the best format, and FAT32 causes a 2-second delay at each start.
- HP 50g *User's Guide*: the 50g works only with cards formatted FAT16 or FAT32.
- HP, *HP 50g: Using a Secure Digital Card with ROM 2.08*: names on the card follow the DOS 8.3 rules (up to 8 characters, no special characters), and longer names are shortened.
