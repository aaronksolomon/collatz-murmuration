#!/usr/bin/env python3
"""Three fixed controls preregistered in JASPER2/04-files/run.md; no search."""
from __future__ import annotations

import hashlib
import json
import platform
import resource
import signal
import time
from math import gcd
from pathlib import Path

N, U, Z = 10456, 6597, 3859
MODULUS = (1 << 8) * 135
WORD = '1110' * 1369 + '10' * 2490


def require(condition: bool, label: str) -> None:
    if not condition:
        raise AssertionError(label)


def add_integer(digest, value: int) -> None:
    """Hash an exact signed integer with unambiguous framing."""
    payload = abs(value).to_bytes(max(1, (abs(value).bit_length() + 7) // 8), 'big')
    digest.update(b'-' if value < 0 else b'+')
    digest.update(len(payload).to_bytes(4, 'big'))
    digest.update(payload)


def integer_hash(*values: int) -> str:
    digest = hashlib.sha256()
    for value in values:
        add_integer(digest, value)
    return digest.hexdigest()


def v2(value: int) -> int:
    require(value != 0, 'valuation of zero is not requested')
    value = abs(value)
    return (value & -value).bit_length() - 1


def build_reference() -> tuple[int, int, int, list[int], str]:
    require(len(WORD) == N and WORD.count('1') == U, 'reference counts')
    rho, dyadic, ternary = 0, 1, 1
    for j, bit in enumerate(WORD):
        if bit == '1':
            rho = 3 * rho + dyadic
            ternary *= 3
        dyadic *= 2
        require((ternary > dyadic) if j + 1 < N else (ternary < dyadic),
                f'reference coefficient first hit at position {j + 1}')
    determinant = dyadic - ternary
    g = gcd(rho, determinant)
    p, q = rho // g, determinant // g
    require(q > 1 and gcd(q, 6 * MODULUS) == 1, 'reference denominator and modulus')
    require(605 * q < p < 68052 * q, 'reference rational-root interval')
    require(605 * determinant < dyadic, 'D / 2^n < 1/605')
    require(960407 < 605 * (1 << 11), 'full-cap eleven-bit bound')
    require(68052 < 605 * (1 << 7), 'low-cap seven-bit bound')
    residues, phase_digest = [], hashlib.sha256()
    inv_q = pow(q, -1, MODULUS)
    numerator = p
    for bit in WORD:
        residues.append((numerator * inv_q) % MODULUS)
        add_integer(phase_digest, numerator)
        require((numerator & 1) == int(bit), 'reference native two-adic parity')
        numerator = (3 * numerator + q) // 2 if bit == '1' else numerator // 2
    require(numerator == p, 'reference exact cyclic numerator')
    return determinant, p, q, residues, phase_digest.hexdigest()


def shadow(k: int, p: int, q: int, residues: list[int]) -> dict:
    length = k * N
    modulus = (1 << length) * MODULUS
    residue = (p * pow(q, -1, modulus)) % modulus
    start = residue + modulus
    require(q * start > p, 'shadow starts above positive rational pin')
    clock = v2(q * start - p)
    require(length + 8 <= clock <= length + 64, 'preregistered agreement-clock limit')
    state, odd_count, max_bits = start, 0, start.bit_length()
    digest, boundaries = hashlib.sha256(), {}
    for j in range(clock + 1):
        add_integer(digest, state)
        require(state > 0 and state % 3 != 0, 'positive three-unit native state')
        if j <= length:
            require(state % MODULUS == residues[j % N], 'periodic full-state residues')
            if j % N == 0:
                boundaries[j] = state
        actual = state & 1
        expected = int(WORD[j % N])
        require(actual == expected if j < clock else actual != expected,
                f'exact first disagreement at {clock}, tested {j}')
        if j < length:
            odd_count += actual
        state = (3 * state + 1) // 2 if actual else state // 2
        max_bits = max(max_bits, state.bit_length())
    add_integer(digest, state)
    end = boundaries[length]
    first_delta = boundaries[N] - start
    require(odd_count == k * U, 'shadow native row counts')
    require(0 < end < start, 'strict nonreturn and endpoint descent')
    require(clock == N + v2(first_delta), 'clock from actual first-return residual')
    power_three = pow(3, k * U)
    excess_num = (end << length) - power_three * start
    excess_den = power_three * start
    require(excess_num > 0, 'positive exponential affine correction')
    require((excess_num << N) < excess_den, 'total log correction < 2^-10456')
    require(q * excess_num == p * ((1 << length) - power_three), 'exact pin residual identity')
    if k == 1:
        require(605 * end > 604 * start, 'one-turn ratio exceeds 604/605')
    return {
        'kind': 'connected_periodic_residue_shadow', 'turns': k,
        'prescribed_steps': length, 'native_updates': clock + 1,
        'first_disagreement_index': clock, 'v2_first_return_delta': v2(first_delta),
        'odd_count_in_prescribed_steps': odd_count, 'observation_modulus': MODULUS,
        'periodic_residue_checks': length + 1,
        'start_bit_length': start.bit_length(), 'end_bit_length': end.bit_length(),
        'maximum_state_bit_length': max_bits,
        'start_end_sha256': integer_hash(start, end),
        'state_stream_sha256': digest.hexdigest(),
        'exponential_correction_fraction_sha256': integer_hash(excess_num, excess_den),
        'exponential_correction_strictly_between_zero_and_2^-10456': True,
        'endpoint_strictly_less_than_start': True,
        'height_exceeds_target_cap': start > 960407,
    }


def two_run_control() -> dict:
    dyadic_modulus = 1 << (Z + 2)
    target = 1 + 3 * (1 << Z)
    residue = target * pow(pow(3, U), -1, dyadic_modulus) % dyadic_modulus
    adjustment = (-residue * pow(dyadic_modulus, -1, 3)) % 3
    least = residue + adjustment * dyadic_modulus
    t = least + 3 * dyadic_modulus
    require(t % 3 == 0 and pow(3, U) * t % dyadic_modulus == target, 'two-run CRT input')
    start = (t << U) - 1
    state, odd_count, power_three, power_two = start, 0, 1, 1
    max_bits, digest = state.bit_length(), hashlib.sha256()
    for j in range(N):
        add_integer(digest, state)
        require(state > 0 and state % 3 != 0, 'two-run positive three-unit state')
        actual = state & 1
        require(actual == int(j < U), 'exact two-run native word')
        odd_count += actual
        if actual:
            power_three *= 3
        power_two *= 2
        require(power_three > power_two if j + 1 < N else power_three < power_two,
                'two-run coefficient first hit')
        state = (3 * state + 1) // 2 if actual else state // 2
        if j + 1 < N:
            require(state > start, 'proper states exceed their entrance')
        max_bits = max(max_bits, state.bit_length())
    add_integer(digest, state)
    require(odd_count == U and state == (pow(3, U) * t - 1) // (1 << Z), 'two-run endpoint')
    require(state % 4 == 3 and state % 3 != 0, 'two-run endpoint residues')
    require(604 * start < 605 * state < 605 * start, 'two-run relative return interval')
    return {
        'kind': 'one_exact_odd_run_followed_by_one_exact_even_run',
        'native_updates': N, 'odd_count': odd_count, 'even_count': Z,
        'start_bit_length': start.bit_length(), 'end_bit_length': state.bit_length(),
        'maximum_state_bit_length': max_bits,
        'start_end_sha256': integer_hash(start, state), 'state_stream_sha256': digest.hexdigest(),
        'crt_parameter_sha256': integer_hash(t), 'endpoint_residue_mod_12': state % 12,
        'relative_return_strictly_between_604/605_and_1': True,
        'all_proper_states_above_start': True,
        'height_exceeds_target_cap': start > 960407,
    }


def main() -> None:
    resource.setrlimit(resource.RLIMIT_CPU, (30, 30))
    resource.setrlimit(resource.RLIMIT_AS, (256 * 1024**2, 256 * 1024**2))
    signal.alarm(30)
    begun = time.monotonic()
    receipt = {
        'status': 'RUNNING', 'scope': 'three preregistered fixed native paths; no census',
        'python': platform.python_version(), 'row': {'n': N, 'u': U, 'z': Z},
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    try:
        d, p, q, residues, reference_hash = build_reference()
        receipt['reference'] = {
            'word_sha256': hashlib.sha256(WORD.encode('ascii')).hexdigest(),
            'determinant_bit_length': d.bit_length(), 'reduced_denominator_bit_length': q.bit_length(),
            'p_q_D_sha256': integer_hash(p, q, d), 'phase_numerators_sha256': reference_hash,
            'scalar_checks': 'PASS',
        }
        receipt['controls'] = [shadow(k, p, q, residues) for k in (1, 2)]
        receipt['controls'].append(two_run_control())
        total = sum(c['native_updates'] for c in receipt['controls'])
        require(total <= 41954, 'total preregistered native-update bound')
        receipt['total_native_updates'] = total
        receipt['status'] = 'PASS_AUTHOR_FIXED_CONTROLS'
    except Exception as exc:
        receipt['status'] = 'FAIL'
        receipt['error'] = repr(exc)
        raise
    finally:
        receipt['elapsed_seconds'] = round(time.monotonic() - begun, 6)
        canonical = json.dumps(receipt, sort_keys=True, separators=(',', ':')).encode()
        receipt['payload_sha256'] = hashlib.sha256(canonical).hexdigest()
        output = json.dumps(receipt, indent=2, sort_keys=True) + '\n'
        Path(__file__).with_name('balance-receipt.json').write_text(output)
        print(output, end='')
        signal.alarm(0)


if __name__ == '__main__':
    main()
