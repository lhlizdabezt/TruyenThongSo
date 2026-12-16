# Independent numerical checks

From the archive root, run `python scripts/check_coursework.py` with Python 3.9 or later. The script compares the five saved theoretical BER values per modulation and verifies the correction of every single-bit error for the six-bit code.

The [complete project](https://github.com/lhlizdabezt/TruyenThongSo/tree/v1.2.5) contains the reference speech recording. The script skips speech calculations when the WAV is missing. In a full checkout it compares the three SNRs with the six-decimal figures from the original run. The recording, assignment briefs and original submission archives are excluded from this download.
