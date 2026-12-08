# Verification scope

Local release candidate, 2026-12-08. Three application views inspected in actual Chrome at 1200 px and 390 px. Desktop Calendar, Cohort and all Evidence disclosures; phone calendars, signed axes, stacked table, all evidence, source links and hashes inspected. Native number input, all four method selections, positive/negative endpoint, both daily/assumption disclosures, filters 108/32/76/11, pagination next/previous, search 108/Open, no-match disabled CSV, invalid 109 constraint/disabled stale export and recovery to 60 observed. Ordinary console errors/warnings empty in the observed normal tab. Direct hash navigation works. Actual downloaded three JSONs(all saved fields and 14 daily outcomes/means/hash/source/limits) and 11 row CSV(all 10 columns/order) independently verified.

## First findings and fixes

Retained first screenshots show clipped phone day labels, narrow table caption and negative axis labels. Abbreviated cells with explicit legend, block-width mobile caption and larger chart margin/phone text fixed and visually rechecked. Evidence number spacing cleaned. First scoped axe scans found a nested complementary landmark on Calendar: presentation aside changed to ordinary finding div. Final six scans (Calendar/Cohort/Evidence ×desktop/phone) report 0 violations. Contrast remains incomplete:13 Calendar nodes (brand symbol and 12 SVG text nodes), one brand symbol on the other views. Independent checked text palette minimum 6.20038:1; not an exhaustive color audit.

## Recovery and keyboard

Actual QA-only data 503 and corrupted-SHA responses show errors, hide unchecked case and expose Retry; both Retry paths recover tocase 5. QA injection and accessibility dependencies are private and excluded from release. Native Tab from case input reaches Load case with a 3 px visible outline. Signed endpoint rerender restores focus to its select. A zoom shortcut attempt left observed 1200 CSSwidth/device ratio 2 unchanged; actual 200%zoom is unverified, not passed. The first failed exact-label automation lookup was resolved using the visible combobox role; it was not an application failure.

## Limits

No spoken reader, OS reduced-motion switch, full keyboard journey or independent usability study. Reduced-motion/print CSS exists; no autoplay. Phone table and visual checks do not prove screen-reader behavior. Performance report, public deployment/artifact/hosted-byte checks and fresh hosted UI/export remain separate publication gates and are not implied by this local QA checkpoint. Preserve those exact-head records separately.

First public deployment run47992721679 passed the independent arithmetic checks and replay, then failed writing analysis/replay.log because the excluded scratch directory did not exist in the clean checkout. The controls script now creates that scratch directory before writing. No sealed input, raw result or website calculation changed. Failed run log retained privately.
