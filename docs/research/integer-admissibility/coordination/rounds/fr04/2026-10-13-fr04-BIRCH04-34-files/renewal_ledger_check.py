"""Independent fixed-witness odd-to-odd renewal ledger (BIRCH04/34).

Only deterministic correctness replay of THREE published CPR1/14 trajectories.
This is NOT a root search, an ARR selector, or a Collatz cycle verifier.
Python 3.12 standard library only.
"""

from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
import sys
from typing import Any

U = 137528045312
Z = 80448749305
MIN_X = 1 << 71
MAX_ROOT = 1 << 75
SOURCE_BLOB = "c5e3bbc5a82c7084521b7fdcd2211f48fbfee98d"


class TraceError(ValueError):
    """Inconsistent arithmetic, source provenance, or truncated packet."""


def mechanical(t: int) -> int:
    if t < 0:
        raise TraceError("Negative phase")
    return t * Z // U


def v2(n: int) -> int:
    if n <= 0:
        raise TraceError("Nonpositive numerator")
    return (n & -n).bit_length() - 1


@dataclass(frozen=True)
class Trace:
    seed_id: str
    root: int
    exponents: tuple[int, ...]
    states: tuple[int, ...]
    heights: tuple[int, ...]
    prefix_exponents: tuple[int, ...]
    first_failure: int
    first_head_crossing: int

    def a(self, t: int) -> int:
        return mechanical(t + 1) - mechanical(t)


def replay(record: dict[str, Any]) -> Trace:
    label = str(record["seed_id"])
    root = int(record["root"])
    es = tuple(int(e) for e in record["exponents"])
    if not (MIN_X + 3 <= root < MAX_ROOT and root % 2 == 1):
        raise TraceError(f"{label}: root outside declared necessary numerical interval")
    if not es or not all(e >= 1 for e in es):
        raise TraceError(f"{label}: missing/nonpositive exponent")
    states = [root]
    prefix = [0]
    heights = [0]
    x = root
    first_bad: int | None = None
    head: int | None = None
    for t, claimed_e in enumerate(es):
        actual_e = v2(3 * x + 1)
        if actual_e != claimed_e:
            raise TraceError(f"{label}: exponent at {t}, claimed {claimed_e}, true {actual_e}")
        x = (3 * x + 1) >> actual_e
        if x % 2 != 1 or x <= 0:
            raise TraceError(f"{label}: nonpositive/nonodd successor at {t + 1}")
        states.append(x)
        total = prefix[-1] + actual_e
        prefix.append(total)
        height = t + 1 + mechanical(t + 1) - total
        heights.append(height)
        if first_bad is None and (height < 0 or x < MIN_X):
            first_bad = t + 1
        if head is None and total >= 34:
            head = t + 1
        if first_bad is None:
            if t + 1 < U and not (1 << height) * root < x < (1 << (height + 1)) * root:
                raise TraceError(f"{label}: physical root-relative floor failed at {t + 1}")
    if head is None:
        raise TraceError(f"{label}: no observed exponent-34 crossing")
    if first_bad is None:
        raise TraceError(f"{label}: missing expected finite stop in saved witness")
    stated = record["first_failure"]
    if first_bad != int(stated["phase"]) or heights[first_bad] != int(stated["height"]):
        raise TraceError(f"{label}: first failure not as pinned to source")
    if states[first_bad] != int(stated["state"]):
        raise TraceError(f"{label}: claimed first failure state wrong")
    return Trace(label, root, es, tuple(states), tuple(heights),
                 tuple(prefix), first_bad, head)


@dataclass(frozen=True)
class Packet:
    source: int
    end: int
    renewal: int
    ell: int
    excess_q: int
    outgoing_surplus: int
    mechanical_gain: int
    signed_debt: int
    source_height: int
    end_height: int
    local_eligible: bool

    def as_dict(self) -> dict[str, int | bool]:
        return dict(source=self.source, end=self.end, r=self.renewal,
                    ell=self.ell, Q=self.excess_q, G=self.outgoing_surplus,
                    delta_U=self.mechanical_gain, signed_debt=self.signed_debt,
                    L_source=self.source_height, L_end=self.end_height,
                    local_eligible=self.local_eligible)


def packet_at(tr: Trace, s: int) -> Packet:
    es = tr.exponents
    if not (0 < s < len(es)):
        raise TraceError("Source must have a recorded predecessor and next exponent")
    if es[s] != 1 or es[s - 1] < 2:
        raise TraceError(f"{tr.seed_id}: phase {s} is not a reset start")
    r_end = s
    while r_end < len(es) and es[r_end] == 1:
        r_end += 1
    if r_end >= len(es):
        raise TraceError(f"{tr.seed_id}: censored renewal after {s}")
    end = r_end
    while end < len(es) and es[end] >= 2:
        end += 1
    if end >= len(es):
        raise TraceError(f"{tr.seed_id}: missing next reset marker for {s}")
    r = r_end - s
    ell = end - r_end
    if r < 1 or ell < 1 or es[end] != 1:
        raise TraceError(f"{tr.seed_id}: invalid packet marker for {s}")
    q = sum(e - 2 for e in es[r_end:end])
    G = ell + q
    u_gain = mechanical(end) - mechanical(s)
    signed = G - u_gain
    if signed != tr.heights[s] - tr.heights[end]:
        raise TraceError(f"{tr.seed_id}: height/word ledger inconsistency")
    h = tr.heights[s]
    eligible = (0 <= h <= 9 and r <= 47 and 1 <= ell <= 44
                and 2 * ell + 5 * q <= 3 * r + 29)
    return Packet(s, end, r, ell, q, G, u_gain, signed,
                  h, tr.heights[end], eligible)


def omitted_between(tr: Trace, v: int, b: int) -> list[Packet]:
    if v > b or v < 1:
        raise TraceError("Reversed or negative connector")
    if v == b:
        return []
    packets: list[Packet] = []
    pos = v
    while pos < b:
        p = packet_at(tr, pos)
        if p.end > b:
            raise TraceError("Interval truncates a reset block")
        packets.append(p)
        pos = p.end
    if pos != b:
        raise TraceError("Unexpected reset endpoint")
    return packets


def pair_ledger(tr: Trace, a: int, b: int, ell: int) -> dict[str, Any]:
    if a < 54 or b <= a or b > tr.first_failure:
        raise TraceError("Not a strictly observed nonwrapping incoming54 pair")
    pa, pb = packet_at(tr, a), packet_at(tr, b)
    if not (pa.ell == pb.ell == ell and pa.local_eligible and pb.local_eligible):
        raise TraceError("Source lengths or local necessary predicates do not agree")
    if b + (pb.end - b) > tr.first_failure:
        raise TraceError("Later packet extends past finite failure")
    v = pa.end
    omitted = omitted_between(tr, v, b)
    d = b - v
    gap_sum = sum(tr.exponents[t] - 1 for t in range(v, b))
    all_surplus = sum(x.outgoing_surplus for x in omitted)
    mech_sum = sum(x.mechanical_gain for x in omitted)
    signed = sum(x.signed_debt for x in omitted)
    pos = sum(max(x.signed_debt, 0) for x in omitted)
    neg = sum(max(-x.signed_debt, 0) for x in omitted)
    if gap_sum != all_surplus or mech_sum != mechanical(b) - mechanical(v):
        raise TraceError("Physical gap and maximal packet decomposition differ")
    if gap_sum != mech_sum + tr.heights[v] - tr.heights[b]:
        raise TraceError("Exact connector endpoint budget failed")
    if signed != tr.heights[v] - tr.heights[b] or pos - neg != signed:
        raise TraceError("Gross packet debts and credits do not telescope")
    if d != sum(p.end - p.source for p in omitted):
        raise TraceError("Packet lengths do not tile the true connector")
    if len(omitted) > d // 2 or all_surplus < len(omitted):
        raise TraceError("Impossible reset-block tiling")
    return dict(seed_id=tr.seed_id, root=str(tr.root), selected_ell=ell,
                selected_sources=[a, b], true_first_reset_image=v,
                endpoint_states=[str(tr.states[v]), str(tr.states[b])],
                incoming54_both_observed=True,
                local_selected_sources_only=True,
                original_ARR_selection="unobserved_global",
                S129_full_license="unobserved_global",
                cycle_closure="not_observed",
                head_crossing=tr.first_head_crossing,
                gap_length=d, omitted_packet_count=len(omitted),
                omitted_packet_types=sorted({p.ell for p in omitted}),
                all_omitted_pass_local_cone_height=all(p.local_eligible for p in omitted),
                gap_total_surplus=gap_sum, delta_U=mech_sum,
                source_heights=[tr.heights[v],tr.heights[b]],
                net_height_debt=signed, gross_height_debits=pos,
                gross_height_credits=neg,
                captured_as_a_word=gap_sum+d>=tr.heights[v]+75,
                omitted_packets=[p.as_dict() for p in omitted])


def audit_fixture(fixture: dict[str, Any]) -> dict[str, Any]:
    authority = fixture.get("authority", {})
    if authority.get("original_git_blob") != SOURCE_BLOB:
        raise TraceError("Wrong CPR1/14 witness source revision")
    raw = fixture.get("witnesses", [])
    if {v.get("seed_id") for v in raw} != {"P0108", "P0149", "P0112"}:
        raise TraceError("Wrong fixed-control witness list")
    traces = {w["seed_id"]: replay(w) for w in raw}
    witness = pair_ledger(traces["P0112"], 58, 116, 3)
    if (witness["true_first_reset_image"], witness["gap_length"],
        witness["omitted_packet_count"], witness["net_height_debt"]) != (62,54,15,0):
        raise TraceError("P0112 repayment falsifier failed")
    if (witness["gross_height_debits"],witness["gross_height_credits"]) != (6,6):
        raise TraceError("P0112 positive/negative packet balance failed")
    if not witness["all_omitted_pass_local_cone_height"]:
        raise TraceError("P0112 omitted control is not fully locally eligible")
    cone = pair_ledger(traces["P0108"],88,98,1)
    if cone["omitted_packet_count"] != 1 or cone["all_omitted_pass_local_cone_height"]:
        raise TraceError("P0108 cone-failure control not reproduced")
    height = pair_ledger(traces["P0149"],66,79,1)
    if height["omitted_packet_count"] != 2 or height["all_omitted_pass_local_cone_height"]:
        raise TraceError("P0149 height-failure control not reproduced")
    # The theorem bound is proved symbolically in the work note.
    for d in range(108,257):
        if (7*d)//12-9 < d//2:
            raise TraceError("Long-gap automatic unit-toll floor arithmetic failed")
    first = traces["P0112"]
    mech_first = [1+mechanical(t+1)-mechanical(t) for t in range(9)]
    if list(first.exponents[:9]) != mech_first or max(first.heights[:10]) != 0:
        raise TraceError("Actual bounded root lacks claimed mechanical early prefix")
    return dict(status="PASS deterministic three-root correctness replay",
                source_git_blob=SOURCE_BLOB,
                total_observed_odd_transitions=sum(len(tr.exponents) for tr in traces.values()),
                finite_first_failures={s:tr.first_failure for s,tr in traces.items()},
                primary=P0112_clean(witness),
                adversarial_controls={
                    "P0108":dict(gap=cone["gap_length"],
                                 source_pair=cone["selected_sources"],
                                 omitted=[(p["source"],p["r"],p["ell"],p["Q"]) for p in cone["omitted_packets"]],
                                 cone_all_eligible=False),
                    "P0149":dict(gap=height["gap_length"],
                                 source_pair=height["selected_sources"],
                                 omitted_heights=[p["L_source"] for p in height["omitted_packets"]],
                                 all_height_eligible=False)},
                first_nine_exponents_mechanical=mech_first,
                statement_scope="Finite true odd paths, row-aligned canonical heights; no original ARR, licensed head or closure")


def P0112_clean(v: dict[str, Any]) -> dict[str, Any]:
    return v


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 renewal_ledger_check.py witness_fixture.json")
    fixture = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(json.dumps(audit_fixture(fixture),indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
