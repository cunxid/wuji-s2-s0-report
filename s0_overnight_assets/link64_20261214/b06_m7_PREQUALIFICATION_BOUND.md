# m7 prequalification obstruction

The sealed candidate cannot pass the unchanged minimum-rejection gate. No holdout measurement is needed to establish this.

Endpoint-map minima for seeds0–4 are `2/7, 1/3, 1/2, 11/24, 1/3`. `Scorer.score` applies each member's default-clamped `np.interp`, then returns the arithmetic mean as F. Thus every finite returned F is at least `107/280 = 0.3821428571428571`, above the strict rejection threshold `F < 0.3`. The bound still exceeds0.3 after a conservative1e-12 numerical margin. A NaN cannot count as a rejection either.

Qualification uses this F directly; its metrics define will-fail by the same strict threshold. The unchanged promotion gate requires at least20 will-fail decisions. The candidate can produce0, so this gate is impossible regardless of labels.

The assertion-based script verified the exact sealed model, matching scorer/core/criteria/promotion source hashes, finite nondecreasing map abscissas and monotonic ordinates (repeated abscissas have identical ordinates), interpolation knots/intervals/exterior clamps, actual endpoint aggregation and return, actual rejection comparison/count, and required minimum. It also verified equivalent interpolation after deduplicating identical knots in memory; the sealed maps were unchanged. The first checker attempt was too strict about repeated abscissas; that failed attempt and correction are retained and ledgered. It created no Scorer, ran no model inference/native job, and read no qualification outcomes.

Preserve m7 as unqualified and all165 qualification references unmeasured. No threshold change, recalibration, retraining, or promotion. This is a deterministic candidate-bound proof, not an observed qualification score. Exact evidence is in `prequalification_bound.json`.
