# The seven manual runs (November 2026)

These analyses were done by hand before the code existed. They now serve as acceptance tests
(`tests/test_manual_runs.py`). The other files in this folder are extracts from the run documents.

| Company | Price used | Weighted value | Decision price | Result |
| --- | --- | --- | --- | --- |
| Duni | SEK 67.6 | SEK 67 | SEK 50 (25% MoS) | Stop at Step 9 |
| Hacksaw | SEK 57.7 | SEK 78 | SEK 55 (30% MoS) | Narrow stop at Step 9 |
| flatexDEGIRO | EUR 24.04 | EUR 25.8 | EUR 20.6 (20% MoS) | Stop at Step 9 |
| RugVista | SEK 70.9 | SEK 67 | SEK 50 (25% MoS) | Stop at Step 9 |
| Careium | SEK 28.1 | SEK 33 | SEK 25 (25% MoS) | Stop at Step 9; rerun scheduled for Feb 11, 2027 |
| Lundin Gold | SEK 658 | SEK 270 | SEK 202 (25% MoS) | Stop at Steps 1 and 9 |
| AcadeMedia | SEK 124.2 | SEK 100 | SEK 75 (25% MoS) | Stop at Step 9; Swedish school-profit policy dominates |

What they taught:

- All seven stopped at Step 9, so either the market is fairly efficient for this method or the margin rule is too
  strict. The paper test must check both.
- A full analysis is expensive, so only a few companies should reach it.
- The calculations were in throwaway scripts and could not be audited. Models now live in versioned code with a
  spreadsheet export.
