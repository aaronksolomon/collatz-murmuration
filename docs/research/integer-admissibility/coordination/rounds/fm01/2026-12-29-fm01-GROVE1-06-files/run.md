# GROVE1 · FM01 Wave 5 · verification record

29 December 2026, Pacific. Review 06. Source [COPPER1/09](../../bi01/2026-12-28-bi01-COPPER1-09-work.md) blob `4785f6ea`, especially lines 21–26, 40–45, 111, 117–125. These are independent implementations checking published statements. Nothing here is a blind forecast. No invocation of another reader. Commands are relative to this directory on Darwin arm64, one local process at a time, standard libraries, exact integer mathematics. Hard wall timeout per invocation, RSS guard at 1 GB, stop on a failed assertion. No omitted trials.

## Run 1 · seed, basis, shifts and windows

Read the hexadecimal literal in line 119 in ascending coefficient order from the low bit. Reconstruct its translated monomial set via the Boolean subset transform. Evaluate every translate on every input of eight bits. Compare all 256 rows, bit by bit, with direct multiplication by the Lucas submasks of the time. Check the unit and period, the claimed peak 126 and 18 peak times, print the histogram, the peak times and the monomial set. Spot-check the whole dilated periods at lengths 512, 1024, 2048, 4096. Check the five-monomial example at 16 and 32. Over all odd seeds of each length 1 to 16 check both multipliers' windows with $D=\lceil16j/25\rceil$, their full dyadic periods at powers of two, the window sandwich, the substitution, and the paired-step inequality. Checkpoints after the seed, dilations, examples and each length. Limit 120 seconds.

```
/opt/homebrew/bin/gtimeout 120 USER_HOME/.local/bin/python3.12 -u verify.py > verify.txt
```
