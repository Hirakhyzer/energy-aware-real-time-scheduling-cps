# V0.2 runtime adaptive EDF

At each occupied slot, enumerate normalized speeds in ascending order. For
each integer deadline through the latest active deadline, sum the ceiling
of each due job's remaining work divided by candidate speed, plus the
same slot demand for future periodic jobs due by that deadline (using
their configured maximum work). Accept the first speed whose cumulative
demand never exceeds available slots. If none passes, use full speed
and increment fallback_slots. EDF selects the executing job.

This is a finite-window, constant-speed screening heuristic, not a
global schedulability proof. Future jobs beyond the window are omitted.
Actual work is assumed known at release. Optional variable work draws
uniform integers from 1 through configured maximum using a seeded RNG;
release order is identical across policies. This is synthetic workload
variation, not measured execution time. Frequency transition overhead
and idle transitions are omitted; speed_changes counts changes between
successive active slots. speed is mean active-slot speed.

Run python -m cpssched --variable-work --seed 7 for matched comparisons.
Report energy together with missed and pending jobs. No physical energy
or safety guarantee is claimed.
