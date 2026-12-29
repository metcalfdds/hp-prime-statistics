# The *Statisticles* icon

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the drawing, the drafting and the checking were done with Claude Fable 5.2 and Claude Opus 5.6 (Anthropic) in December 2026.*

The flower with a bell curve at its centre is the icon of the *Statisticles*. This folder holds it in the shapes that a browser, a phone and a tablet ask for. `make_icon_v2.py` draws every file here (`python3 -I make_icon_v2.py OUTDIR`; it needs `cairocffi` and Pillow), so a file is never edited by hand.

| File | Shape | Who uses it |
|---|---|---|
| `favicon.ico` (16 to 256 pixels), `favicon-16.png`, `favicon-32.png`, `favicon-48.png`, `favicon-96.png` | rounded square, clear corners | the tab and the bookmarks of Safari, Firefox, Chrome and Edge; a Windows shortcut |
| `apple-touch-icon.png` (180 pixels) | purple to every edge, no clear pixel | the Home Screen of an iPhone or iPad, which rounds the corners itself |
| `android-icon-192.png`, `android-icon-512.png` | rounded square, clear corners | the Home screen of an Android phone |
| `android-icon-maskable-512.png` | purple to every edge, the flower inside the middle four fifths | an Android phone that cuts icons to its own shape; it is named by a web app manifest |
| `statisticles-icon.svg` | rounded square | print, or any size |

## Where the icon is in use

- **statisticles.com** (all 16 pages, since 28 December 2026): the site's own icon line names the 256-pixel flower of 16 December, and the site's head code names copies of `favicon-32.png`, `android-icon-192.png` and `apple-touch-icon.png` in the site's media storage. Each copy was read back from its public address and is the same as the file here, byte for byte.
- **The 25 web pages of this repository** (since 29 December 2026, [round 145](../verify/round145/README.md)): three lines after the title of each page name `favicon-32.png`, `android-icon-192.png` and `apple-touch-icon.png` in this folder. The Prime Loader and the Data Loader have the 32-pixel picture written into the page itself, because each must also work as one downloaded file, and name only `apple-touch-icon.png` here. When a picture here changes, build those two pages again.

## What was checked, and what was not

Checked on a PC: each PNG file has the size its name gives; `apple-touch-icon.png` and `android-icon-maskable-512.png` have no clear pixel; the others have clear corners; `favicon.ico` holds seven sizes. Checked on the live site on 28 December 2026: all 16 pages of statisticles.com carry the lines, and a browser loads each picture at the size its line gives. Tested by Roger on his iPhone, 28 December 2026: "the icon looks great on my iPhone" (the Home Screen icon of statisticles.com). Tested by Roger on his iPad the same evening: "Ok both the Statisticles and bitemark icons both look great on my iPad". Checked in Chromium on 29 December 2026: `verify/round145/icons_check.js` opened all 25 web pages of this repository and drew each picture that they name at the size its line gives. Not checked: no file here has been seen on a real Android phone or Mac yet, and the pages of this repository have not been opened on a phone or a tablet since they got the icon.
