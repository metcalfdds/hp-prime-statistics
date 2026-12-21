# Norm3_beta_ver02: changes (20 December 2026)

Round 99 of 20 December 2026, the usability check that followed the freeze (usability only: menus, prompts, soft keys, Esc and readability; no number was recomputed). Norm3 takes three numbers, `Norm3(μ, σ, x₀)`, and the book types them in Home. A student who starts it the other way, from the Program Catalog with Run, gets the calculator's own form for the three numbers, and that form starts at 0, 0, 0. OK there gave "σ must be > 0" before any picture (the Virtual Calculator, 20 December 2026, `verify/round99/`). Three zeros now draw the standard normal, N(0, 1), with x₀ = 1.

## What changed

1. **The title, line 4**: `// NORM3 - beta ver01` became `// NORM3 - beta ver02`.
2. **The header's history, lines 26 to 30**: a new entry, round 99's, which says what changed and why.
3. **Lines 568 to 570**: before the check of σ, two comment lines and one statement: `IF mu == 0 AND sd == 0 AND n3X0 == 0 THEN sd := 1; n3X0 := 1; END;`. Any other three numbers go on as before: σ = 0 with any other μ or x₀ still gives "σ must be > 0", and every other refusal is unchanged.

No other line changed. The file has 1,148 lines (Norm3_beta_ver01 had 1,140). `verify/round99/make_norm3_ver02.py` builds it from beta ver01 by these exact replacements. The name to type is still `Norm3(μ, σ, x₀)`; the Program Catalog lists it as `Norm3_beta_ver02`.

## For the book

No screen, menu item or soft key changed. The steps that send the student to Norm3 can now also say: in the Program Catalog, tap Run and then OK, and Norm3 opens on the standard normal. A figure that shows the Program Catalog with Norm3 in it would show `Norm3_beta_ver02`.

## Checks

- `verify/verify_Norm3_beta_ver02.py` (its output is beside it): the build gives the file byte for byte (B); Norm3(0,0,0) draws what Norm3(0,1,1) draws, screen for screen, and the arrow, + and Enter keys act on it the same way, where beta ver01 gave "σ must be > 0" (1); twelve other calls, every refusal among them, give the same screens and line in both versions (2); the routine that differs is `Norm3` alone, and the one code line that changed is the new statement (3); every string on a screen was in beta ver01 (4); 300 runs of the monkey test from Norm3(0,0,0) all end OK (5); the gate, `case_scan_v3`, `fleet_names_v2` and `screen_text_v1` pass (6); the checked file holds this source (K).
- `tools/ppl_gate_v1e.py` (`verify/round99/gate_Norm3_beta_ver02.txt`): PASS, the kit's lint 0 errors, the full parse OK, as beta ver01.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), on Roger's Windows PC: see `verify/round99/README.md`.

## On a G1 or a G2

1. Put `Norm3_beta_ver02.hpprgm` on the calculator (the Prime Loader's Sample for Volume I), which takes the older copy off first.
2. In the Program Catalog, move the highlight to it and tap Run. The form asks for mu, sd and x₀, all 0.
3. Tap OK: the standard normal should appear, with x₀ = 1 and P(X ≤ 1) = 0.8413.

## Unresolved

- Not yet on a G1 or a G2 as this version.