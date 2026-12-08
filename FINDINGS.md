# Calendar sensitivity: what the comparison can pick up

This is an original, deterministic diagnostic inspired by the scheduling and analysis examples in CASEbot (Ishita, Kaliappan, Rashik, Epstein and Karkar, CHI 2026). It is not the authors’ system, participant study, rubric or a clinical experiment. No model API, participant data or upstream implementation was used.

## Question and result

For a specified intervention-minus-control mean, can limited swaps reduce sensitivity to bounded trend, weekday and carry-over effects while keeping assignment and measurement counts fixed?

Across 108 authored contexts, the robust limited-swaps calendar has a smaller sharp worst-case bias bound than a weekday-first control in 32 contexts, ties in 76, and is larger in 0. It improves over the original calendar in 67 contexts. In 75 contexts it remains above the unrestricted oracle. None of the 432 selected receipts has a zero bound. These counts describe this fixed finite cohort; no sampling uncertainty or population estimate is attached.

Robust optimization guarantees it cannot lose on its own exact objective when the control is in the same feasible set. Thus the no-loss count is a consistency check, not evidence of broad method superiority. The informative observations are how often the strong simple control differs, which components trade off, how much bias remains, and the flexibility required. In 11 contexts a smaller total bound includes a larger individual bias component. The authored box bounds are assumptions, not estimated effect sizes.

## Concrete case 5

Complete observations, alternating calendar, one-day carry-over, two editable assignments, endpoints locked. Both observed condition counts are 7. Original and weekday-first calendar 10101010101010 have bound 3/5 (trend 1/10 plus carry-over 1/2). Robust calendar 10001010111010 swaps day indices 2 and 9, keeps weekday balance, and has bound 11/35 (trend 1/10 plus carry-over 3/14). Oracle 10001110111000 has bound 6/35 but changes more days than the limited budget. All rational values and attaining outcomes are in results/study.json. Outcome units are arbitrary; lower bound does not establish that changing a real person’s schedule is feasible or safe.

## What the certificate means

Under Y_d=alpha+tau*z_d+beta*d+a_weekday+gamma*L_d, the specified observed mean difference equals tau plus a nuisance contribution. Independent symmetric bounds on beta, each weekday term and gamma yield an exact maximum absolute contribution. A saved nuisance vector attains the positive endpoint and its negative attains the opposite endpoint. This is a deterministic sensitivity interval, not a confidence interval, health effect estimate, causal-identification certificate or guarantee under unmodeled effects. Missing outcomes are fixed and known. Prehistory is zero and lag kernel is fixed.

The app will show neutral A/B assignment calendars, observed/missing outcomes, locks, changed days, component breakdown and a constructed witness. It will distinguish all saved results from arithmetic recomputed in the browser. The paper also proposes graphs, accounting for adaptation, and other analyses; the diagnostic does not claim its all-days mean is the only valid analysis.

## Validation and failures

Production uses Fraction arithmetic and combinations; an independently written checker enumerates 14 bit integers and computes integer weighted coefficients. It verifies all policy optima, tie counts, constraints and 432 saved receipts; direct daily response construction at 512 box corners per receipt gives 221,184 checked corner responses. Six known examples, seven saved-field mutants, seven malformed inputs and 1,944 algebraic/property checks passed, followed by a byte-identical replay. The property count is 432 each time-origin, weekday relabeling, unit scaling and offset, plus 144 no-carry complements and 72 budget nesting checks.

Two hand-derived expectations for the dairy example were initially wrong:11/70 omitted weekday imbalance;31/70 counted half of it. Wednesday and Friday are assigned B on both weeks; Thursday and Saturday are A on both weeks. Four coefficients have magnitude 2/7, giving weekday contribution 4/7 plus trend 11/70, total 51/70. The first two controls scripts and failure record are retained privately. Production, independent checker, sealed cohort, protocol and raw results did not change. Do not claim a production failure or silently remove this correction.

## Unrun work

No clinical trial, participant interaction, real outcomes, powered experiment, medical advice, randomization guarantee, adherence model, nonlinear carry-over, unknown lag or stochastic uncertainty. No claim of novel robust optimization. User comprehension and usefulness remain to be evaluated. The local application and scoped desktop/phone/accessibility/recovery/export checks are recorded in QA.md. Public release and hosted verification are separate gates.
