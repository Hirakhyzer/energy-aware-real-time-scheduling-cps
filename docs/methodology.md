# Experimental methodology

Research question: how does processor speed selection affect modeled energy and deadline satisfaction under identical periodic workloads?

Use identical tasks, horizon, release phase and power model across policies. Report absolute normalized energy and missed/released jobs. Treat overloaded cases as stress tests, not evidence of feasibility. The simulator uses exact rational work and energy arithmetic internally; exported energy is floating point.

The active power curve is an illustrative cubic proxy, not calibrated electrical power. The model omits I/O, interrupts, context switches, thermal effects, battery dynamics and plant feedback. Whole-slot charging includes unused capacity in the final execution slot. The current policy is utilization-based static DVFS; runtime adaptation remains future work.

Background reading: Liu and Layland, Scheduling Algorithms for Multiprogramming in a Hard-Real-Time Environment (1973), https://doi.org/10.1145/321738.321743 . This implementation is a discrete-time experiment, not a proof of the continuous-time scheduling results.
