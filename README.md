# Calendar Counterweight

Inspect how a two-week condition comparison can pick up time trends, weekday effects and carry-over. Open a saved calendar, compare limited swaps with a weekday-first control, inspect a constructed response that attains the bound, and export the exact assumptions and evidence.

Independent companion inspired by CASEbot (Ishita, Kaliappan, Rashik, Epstein and Karkar, CHI 2026). Three schedule structures are transcribed from its appendix. Code, nuisance model and 108-context diagnostic are original. No model API, participant data or clinical recommendation.

- Application: https://harsh23kashyap.github.io/calendar-counterweight/
- Source paper: https://doi.org/10.1145/3772318.3791551

## Findings

Robust limited swaps have a lower sharp worst-case bias bound than weekday-first balancing in 32 of 108 authored contexts, tie in 76 and are higher in 0. 67 improve over original schedules; 75 remain above an oracle with extra flexibility. Eleven contexts trade a larger individual component for a smaller total. Optimization guarantees no loss on its own matched objective; these counts are not evidence of health efficacy or general superiority. Bounds use invented assumptions in arbitrary units, not confidence intervals. See FINDINGS.md and PROTOCOL.md.

Default case 5 preserves seven observed outcomes per condition and locked endpoints. Weekday-first bound 3/5 becomes 11/35 with two changed assignments; the app shows precisely which days and why. Fixed lag, zero prehistory and missing-outcome assumptions matter.

## Reproduce

Python 3.12 or later, standard library only:

```sh
python research/generate_inputs.py
python research/study.py
python research/check_study.py
python research/controls.py
python build.py
python -m http.server 8000 --directory website
```

Inputs/generator/protocol hashes must match seal.json. Independent integer enumeration checks all 108 policy optima and 432 receipts. Direct response simulation checks 512 box corners per receipt. Six known cases, seven corruption controls, seven malformed inputs, 1,944 properties and byte-identical replay are recorded. Two incorrect hand-derived known-case expectations were caught and corrected without changing sealed inputs or results; see DEVIATIONS.md.

Source/build files are in src/ and build.py; the compact payload is a derivative of the raw exact results. The HTML binds its SHA256 and the browser checks it before enabling case use. Exports distinguish payload, raw study and sealed input hashes. No external runtime library or model service.

QA.md describes scoped local checks and unverified manual work. Deployment and hosted verification are separate evidence. SOURCES.md and NOTICE.md identify attribution, source coverage and permissions. The repository excludes private contact notes, acquisitions and execution history.
