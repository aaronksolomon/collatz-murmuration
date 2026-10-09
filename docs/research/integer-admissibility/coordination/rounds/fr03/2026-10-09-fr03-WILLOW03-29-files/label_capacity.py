"""WILLOW03/29: exact all-length weighted synchronized-reset label capacity.

Run only after publication of owned prerecord under WILLOW03/29-files/run.md.
Uses no orbit generator, search, or nonstandard dependencies.
"""
from __future__ import annotations
from fractions import Fraction
from math import comb
import json

LOWER = Fraction(145_893_750, 17)
PER_PAIR_CAP = Fraction(535_029, 3_200)


def ceildiv(a: int, b: int) -> int:
    return -(-a // b)


def row(ell: int) -> dict:
    rmin = max(1, ceildiv(2 * ell - 29, 3))
    labels = []
    for r in range(rmin, 48):
        qmax = (3 * r + 29 - 2 * ell) // 5
        assert qmax >= 0, (ell, r, qmax)
        labels.append((r, qmax))
    P = sum(q + 1 for r, q in labels)
    T = (LOWER // (PER_PAIR_CAP * P)) + 1
    assert T >= 53
    allowed = []
    rejected = 0
    candidates_by_q = {}
    borderline = []
    for r, qmax in labels:
        for q in range(qmax + 1):
            E = r + 2 * ell + q
            words = comb(ell + q - 1, q)
            for h in range(10):
                max_lifts = 1 << max(0, h + 68 - E)
                upper = words * max_lifts
                if upper >= T:
                    allowed.append((r, h, q, upper, words, max_lifts))
                    candidates_by_q[q] = candidates_by_q.get(q, 0) + 1
                else:
                    rejected += 1
                    if q<=1: borderline.append((r,h,q,upper))
    if not allowed:
        status = 'contradiction_to_label_repertoire'
        q_min = None
        min_survivor = None
    else:
        status = 'nonfiring_exists_capacity_label'
        q_min = min(z[2] for z in allowed)
        min_survivor = min(allowed, key=lambda z:(z[2], z[3],z[0],z[1]))
    return {'ell': ell, 'rmin': rmin, 'rQ_type_count': P,
            'forced_same_label_sources': int(T),
            'minimal_Q_possibly_supporting_forced_label': q_min,
            'label_model_status': status,
            'number_possible_r_h_Q_labels': len(allowed),
            'number_rejected_r_h_Q_labels': rejected,
            'smallest_Q_survivor': {'r':min_survivor[0], 'h':min_survivor[1],
             'Q':min_survivor[2], 'max_lifts_times_words':min_survivor[3],
             'full_word_compositions':min_survivor[4],
             'source_lifts_per_word':min_survivor[5]} if min_survivor else None,
            'possible_by_Q': candidates_by_q if ell in (1,20,30,31,32,33,35,44) else None,
           }


def main() -> None:
    rows = [row(ell) for ell in range(1, 45)]
    assert max(x['rQ_type_count'] for x in rows) <= 977
    assert 52 * PER_PAIR_CAP * 977 < LOWER
    assert all(x['forced_same_label_sources'] >= 53 for x in rows)
    assert all(x['minimal_Q_possibly_supporting_forced_label'] is None or
               x['minimal_Q_possibly_supporting_forced_label'] >= 2 for x in rows if 32<=x['ell']<=44)
    assert rows[30]['minimal_Q_possibly_supporting_forced_label'] >= 1
    result = {'identity':'WILLOW03/29 original actual ARR selected label capacity',
              'one_root_compulsory_mass_lower_exact':str(LOWER),
              'pair_label_weight_factor':str(PER_PAIR_CAP),
              'not_a_cycle_exclusion':True,
              'no_actual_witness_generated':True,
              'rows':rows}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__=='__main__':
    main()
