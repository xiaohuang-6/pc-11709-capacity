# PC-11709 sufficient conditions for exact capacity

[proof.md](proof.md) gives a sufficient test, a strong minimum-entropy additivity theorem, a characterization of the minimizing inputs under strict inequalities and a stability bound. The open sets include channels of full Choi rank preserving entanglement. The proof uses King's depolarizing-channel theorem. It is independent of a numerical search.

Run `python3 verify.py` with the standard library. It checks rational examples and uses the same strict tests on 1024 finite-decimal spectra in `spectra.json`. Axis numbers start at zero. For each spectrum the scan tries the largest absolute multiplier as the distinguished axis and x on the grid from 0 to 0.99 by 0.01 for the positive case. The negative case uses x=0. Accepted examples are checked in rational arithmetic. A missing certificate gives no converse.

The scan certifies 20 positive and six negative examples. Six have normalized Choi overlap greater than 1/d. A false witness field means the overlap test did not detect entanglement. Exact capacities for the certified spectra are the formulas in (3), evaluated at the listed multiplier. See `check_output.txt`.

Text and data under CC BY 4.0. Code under Apache-2.0.
