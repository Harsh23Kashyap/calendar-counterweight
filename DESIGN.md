# Calendar Counterweight — application design

The workbench supports explicit review of calendar constraints and sensitivity, with fixed source evidence and neutral A/B labels.

Audience: a researcher reviewing a proposed two-week comparison. Task: see which assignments and missing outcomes determine sensitivity, compare fixed-count swaps, and export an audit with exact assumptions and evidence. No clinical recommendations or personal-data form.

Considered three directions: a conversational clone would falsely imply model/system reproduction; an article-only site would not make the research usable; a calendar workbench makes the constraint and trade-off directly inspectable. Choose the workbench. Name: Calendar Counterweight. Not a university or professor’s official website.

Use a technical calendar aesthetic: pale blue paper, dark navy type, mustard changed-day marks and blue filled B assignments. Condensed serif or local Georgia display with readable monospace labels and a sans body; visible label A/B accompanies color. Strong horizontal calendar rows with weeks explicitly labeled; rounded app cards are unnecessary. On phone use 7 columns for each separate week, never squeeze 14 days horizontally. Component plot and witness chart carry units and table equivalents. No decorative imagery.

Three views:

1. Calendar: open saved case(default 5), compare original/weekday-first/robust/oracle. Show B-bound and three nuisance components, actual changed days, observed A/B counts, edit budget, locks and oracle’s extra-flexibility status. Calendar renders all four schedules or selected/baseline pairs with textual legend, missing-observation marks and differences. A constructed response chart with positive/negative attaining endpoint control recomputes condition means in the browser; show tau=0 and arbitrary outcome units. An exact daily table exposes date index, assignment, observation mask, lag, weight and outcome. Export the selected receipt, source input, sign, browser means, source URLs and hash identifiers. Never imply a model was run.
2. Cohort:108 searchable/filterable saved contexts; verdict lower/tie, anchor, observation mask, carry profile, edit budget. Paginate, show total and matching denominators; Open retains method choice and returns to Calendar; CSV includes all matching saved cells. Empty state disables export. Oracle never conflated with matched comparison.
3. Evidence: paper reported plan scores versus our diagnostic; protocol/model; validation; two corrected hand-derived expectations; assumptions and unrun work. Expand long details. Source links and exact rational values are available without overwhelming the opening.

Fetch a compact checked data payload with visible loading/error/retry; verify file SHA. Strict case range 1..108; dirty/invalid inputs cannot silently export the old case. All form controls labeled, visible focus, semantic navigation/heading order, scoped status announcements. Native export is disabled until data and case are valid. No autoplay; a user-triggered chart transition may use short opacity/movement with reduced-motion support. Browser only runs deterministic arithmetic, with no network model calls.

Acceptance: every exposed component desktop/390 px phone, manual focus journey and scoped axe, numeric contrast, supported zoom/reduced-motion checks or explicit gaps, failure injection/recovery, actual downloaded JSON/CSV compared field-by-field independently, and all exact-head artifact/hosted release gates. Capture first states and failures, critique/fix/recheck. Nothing is published or counted until those gates pass. Current implementation: all three views built and locally inspected; see QA.md.


