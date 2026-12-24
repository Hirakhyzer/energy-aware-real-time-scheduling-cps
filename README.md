# Energy-Aware Real-Time Scheduling for CPS

A simulation-only research framework for deadline-constrained embedded scheduling and modeled processor energy.

## Quick start

Python 3.10+; no third-party runtime dependencies.

    python -m cpssched
    python -m unittest discover -s tests -v

The CLI emits CSV for three deterministic synthetic workloads and three policies: fixed-speed EDF, fixed-speed rate monotonic, and utilization-based DVFS EDF.

## Model and metrics

Periodic independent tasks have integer periods and execution demands in full-speed work units, implicit deadlines, and synchronous releases. A single preemptive processor runs in unit time slots. Available normalized speeds are 0.25, 0.5, 0.75 and 1.0. Active power is 0.1 + speed cubed; idle power is 0.05. Energy is the sum of slot power in normalized units. No switching overhead is modeled.

The DVFS policy chooses the smallest speed at least equal to total utilization (or full speed if overloaded). This is a static workload-aware baseline, not a runtime adaptive controller. Slot quantization can cause deadline misses even when continuous-time utilization is feasible.

The simulation horizon is a whole hyperperiod for the bundled workloads. Jobs unfinished at their deadline are dropped; completions exactly at the deadline count as successful. CSV reports released, completed, missed, pending and energy. Compare energy alongside deadline misses, never in isolation.

## Research roadmap

- v0.1: deterministic simulator and baseline comparison.
- v0.2: runtime slack reclamation and variable execution demands.
- v0.3: seeded workload sweeps and control-quality coupling.

No hardware measurements or scientific novelty claims are made. See docs/methodology.md.
