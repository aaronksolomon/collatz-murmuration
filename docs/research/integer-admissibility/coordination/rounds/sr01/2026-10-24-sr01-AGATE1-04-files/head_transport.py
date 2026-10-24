"""Transport one published head nonadmission to the integer canonical cap."""
from __future__ import annotations
import argparse
import hashlib
import json
import signal
import time
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path


def decimal(a: int, b: int) -> str:
    with localcontext() as ctx:
        ctx.prec = 24
        return str(Decimal(a)/Decimal(b))


def main(phase_a: Path, output: Path) -> None:
    signal.alarm(30)
    started = time.monotonic()
    with (phase_a/'evidence.jsonl').open() as stream:
        constants = json.loads(next(stream))
        mechanical = json.loads(next(stream))
    n, u = 10456, 6597
    if mechanical['name'] != 'canonical_mechanical':
        raise ValueError('Incorrect saved profile')
    C, D = int(constants['C']), int(constants['D'])
    head = mechanical['bits'][:21]
    positions = [j for j, bit in enumerate(head) if bit == '1']
    if positions != [(n*t)//u for t in range(len(positions))]:
        raise ValueError('Head does not use this row canonical positions')
    translation = count = 0
    departures = []
    for j, bit in enumerate(head):
        if bit == '1':
            translation = 3*translation+(1 << j)
            count += 1
        else:
            if j+1 >= len(head) or head[j+1] != '1':
                raise ValueError('First-departure next one is not adjacent')
            loss = Fraction(1 << j, 3**(count+1))
            departures.append({'j': j, 'prior_odds': count,
                               'normalized_loss': str(loss)})
    modulus = 1 << len(head)
    address = (-translation*pow(3**count, -1, modulus)) % modulus
    if address != 1989627 or modulus != 2097152:
        raise ValueError('Mismatch with ONYX published cylinder')
    if address <= C//D:
        raise ValueError('Cylinder is not empty under canonical cap')
    if [row['j'] for row in departures] != [2,5,8,10,13,16,18]:
        raise ValueError('Wrong departure choices')
    alpha = min(Fraction(row['normalized_loss']) for row in departures)
    if alpha != Fraction(256,2187):
        raise ValueError('Wrong uniform loss')
    new_numerator = C-256*3**(u-7)
    if new_numerator <= 0:
        raise ValueError('Unexpected nonpositive numerator cap')
    floor_cap = new_numerator//D
    # Greatest integer <= floor_cap in the inherited native minimum classes.
    native_ceiling = max(12*((floor_cap-r)//12)+r for r in (7,11))
    result = {
        'status': 'PASS: strictly smaller integer canonical-root cap',
        'author_check_not_independent_review': True,
        'peer_source_blob': '227bd4f7a7bf2aa39ca1e5b9c7e075045d37a544',
        'n': n, 'u': u, 'head_bits': head, 'head_odds': count,
        'head_translation': translation, 'head_address': address,
        'head_modulus': modulus, 'departure_choices': departures,
        'uniform_normalized_loss': str(alpha),
        'old_mechanical_cap_floor': C//D,
        'new_integer_root_cap_exact_recipe': '(C-256*3^6590)/(2^10456-3^6597)',
        'new_cap_approx': decimal(new_numerator, D),
        'new_cap_floor': floor_cap,
        'native_7_or_11_mod12_ceiling': native_ceiling,
        'same_bound_covers_true_minimum_without_root_identification': True,
        'work': {'formal_affine_updates': len(head), 'loss_choices': len(departures),
                 'new_trajectories': 0, 'transitions': 0,
                 'elapsed_seconds': round(time.monotonic()-started, 6)},
        'sha256': {'head_transport.py': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                   'phase_A_evidence.jsonl': hashlib.sha256((phase_a/'evidence.jsonl').read_bytes()).hexdigest()}
    }
    with output.open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps(result, indent=2), flush=True)
    signal.alarm(0)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--phase-a', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    main(args.phase_a, args.out)
