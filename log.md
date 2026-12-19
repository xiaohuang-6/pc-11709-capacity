# Work record

The parent study optimized one- and two-use output entropy for qutrit and dimension-five generalized Pauli channels. In several sampled channels the numerical rate was within solver tolerance of the distinguished-axis rate. Numerical agreement at finitely many uses leaves higher powers unresolved.

I sought a direct global certificate by bounding the off-diagonal entropy loss in terms of the classical concentration deficit. In a measure-and-prepare region this yields a bound under any companion channel. Convex interpolation with a depolarizing channel with the same axis outputs then admits non-entanglement-breaking channels. A separate negative-axis argument uses a quadratic lower interpolation for entropy at fixed purity. The numerical samples are not used in the analytic derivation.

The file spectra.json records only the multipliers from tasks 4 through 7 of the study. Labels combine task and zero-based sample numbers. These are reproducible from NumPy's default_rng seeded with [11709, task, sample]. Set d=3 for even task and d=5 otherwise, draw a symmetric Dirichlet vector of length d+2 and concentration 0.3 per component, and use (d times the sum of the first and each subsequent entry, minus one) divided by d−1. For the certificates the saved decimals define the inputs exactly.

Literature and issue checks included [Nathanson and Ruskai](https://arxiv.org/abs/quant-ph/0611106), [Siudzińska](https://arxiv.org/abs/1908.03917), [Amosov](https://arxiv.org/abs/2103.08515), [Ji](https://arxiv.org/abs/2608.20726), [King](https://arxiv.org/abs/quant-ph/0204172), and the three issue links in proof.md. These checks do not establish absolute priority. Known benchmark failures remain outside the sufficient tests.
