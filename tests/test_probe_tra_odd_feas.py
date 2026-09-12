"""Independent small-domain checks of the two-shadow parameter sieve."""

import pytest

from tools.probe_tra_hidden import trajectory
from tools.probe_tra_odd_feas import parameters


@pytest.mark.parametrize("rank,odd,slack", [(1, 2, 1), (1, 3, 2), (2, 2, 3), (1, 2, 5)])
def test_parameters_against_integer_histories(rank, odd, slack):
    upper = 100000
    word = "101" * rank + "1001100" + "1" * odd + "0" * slack
    expected = []
    for b in range(1, (upper + 1) // 3 ** (odd + 1) + 1):
        j, rem = divmod(2 ** (odd + 5) * b + 1, 3 ** (2 * rank + 2))
        x, rem2 = divmod(3 ** (odd + 1) * b - 1, 2**slack)
        if rem or rem2:
            continue
        states = trajectory(2 ** (3 * rank + 2) * j - 7, word)
        assert states[-1] == x
        if min(states) > 0 and max(states) <= upper:
            expected.append(b)
    assert list(parameters(rank, odd, slack, upper)) == expected


def test_invalid_domain():
    with pytest.raises(ValueError):
        parameters(0, 2, 1, 100)
