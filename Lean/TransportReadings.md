# Chapter 23 I–P · Readings, gaps and lifts

[TransportReadings](Checked/TransportReadings.lean) checks five local deductions. In CH23.LEM009 the two polynomials agree at degree two and differ by an exact signed cubic at degree three. CH23.LEM014 rules out two long gaps in the indicated range. CH23.THM025 checks the local valuation threshold. CH23.THM043 checks the three numerical inequalities after clearing denominators.

[Finite tests](../Certificates/ch23_readings.py) check the rational interpolation construction, window counts, simultaneous lifts and examples of the local Fourier bound. The complex arithmetic is a floating-point diagnostic. The extremal moment theorem, enumeration formula, valuation argument and Fourier estimate have written proofs.

## Session 060 · 16 December 2026

Lean 4.36.0 compiled all five declarations with warnings treated as errors. The diagnostics for two_draws, third_draw and lift_threshold list propext, Classical.choice and Quot.sound. The report for two_gaps lists propext and Quot.sound. The proof of three_frequency_cut uses no axioms.

SHA-256 `59c7d67387e9db7d56bfa68e80f9c33889f2bf2ef32b297a6ec41b6e1917e17b`
