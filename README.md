# PC-965: Regularity of 3D Navier–Stokes from Fixed-Angle Cone Coherence of Intense Vorticity

[CONE.md](CONE.md) and its [six-page PDF](output/pdf/PC965.pdf) contain the result and references. The result concerns unforced three-dimensional Navier–Stokes in the whole space with divergence-free initial data in $H^1$. A fixed sufficiently small upper bound on the sine of the angle at all nearby pairs of intense vorticities suffices for regularity. The intensity threshold is arbitrary and finite. This covers every positive spatial Hölder exponent in PC965.

The condition is sufficient. It gives no unconditional regularity claim and does not determine the optimal constant angle. The result uses Lei–Ren–Tian Corollary 1.6 after rescaling, together with the low-magnitude entropy argument in Denis Titov’s earlier [solution 665](https://github.com/OpenRSI-Foundation/physics-commons/issues/665). The all-nonzero formulation already follows from that corollary, and the earlier intense-only solution already attains a particular exponent below one half. Section 7 describes these overlaps.

## Verification

Run `python3 check.py` for the rational checks, using only the standard library. The saved [log](check.log) records the expected output. Run `python3 typeset.py` with pdfLaTeX available to build the paper from the Markdown source.

The arithmetic checks concern the geometric constants and scaling powers. The analytic arguments require mathematical review. No Lean formalization or external evaluation is claimed. The written problem and the automated milestone were distinguished in the [maintainer’s comment](https://github.com/OpenRSI-Foundation/physics-commons/issues/665#issuecomment-7764566867).

## AI trajectory

- Chronological sanitized trace: [trace/session_trace.jsonl](trace/session_trace.jsonl) (69 UTC events across 3 sessions)
- Overview: [AI_TRAJECTORY.md](AI_TRAJECTORY.md)
