"""Exact proper-policy games on pinned critical-root survivor carriers."""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Callable

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_cover import BASE, Run, check_equal, load_profiles, root_inventory
from tools.probe_tra_root import root_key, root_states

PREFIX = "TRA-join-01"


def merge_states(current: tuple[int, ...], response: dict, offset: int) -> tuple[tuple[int, ...] | None, str]:
    if response["retained"] == 0:
        return None, "individual_" + response["branch"]
    if response["retained"] != 1:
        raise ValueError("pinned-state regime required")
    window = response["prefix"].get("prefix_progression")
    if window is not None:
        check_equal(response["prefix"]["states"][0]["state"], window["first"], "retained candidate trace")
    assignment = list(current)
    value_positions = {x: j for j, x in enumerate(current) if x}
    for item in response["prefix"]["states"]:
        position = (offset + item["j"]) % len(current)
        value = item["state"]
        if assignment[position] and assignment[position] != value:
            return None, "transport_reject"
        if value in value_positions and value_positions[value] != position:
            return None, "distinctness_reject"
        assignment[position] = value
        value_positions[value] = position
    return tuple(assignment), "survivor"


class PinnedGame:
    def __init__(
        self,
        keys: list[list[tuple]],
        responses: list[list[dict]],
        members: list[list[int]],
        emit: Callable[[dict], None] = lambda _r: None,
    ) -> None:
        self.keys, self.responses, self.members, self.emit = keys, responses, members, emit
        self.n, self.full = len(keys[0]), (1 << len(keys)) - 1
        self.memo: dict[tuple, dict] = {}
        self.nodes: dict[int, dict] = {}

    def indices(self, mask: int) -> list[int]:
        return [i for i in range(len(self.members)) if mask >> i & 1]

    def proper(self, mask: int) -> bool:
        indices = self.indices(mask)
        return len({self.members[i][0] for i in indices}) >= 2 and len({self.members[i][2] for i in indices}) >= 2

    def answers(self, mask: int, query: int) -> list[int]:
        groups: dict[tuple, int] = defaultdict(int)
        for i in self.indices(mask):
            groups[self.keys[i][query]] |= 1 << i
        return list(groups.values())

    def transition(self, assignment: tuple[int, ...], child: int, query: int) -> tuple[tuple[int, ...] | None, str]:
        representative = self.indices(child)[0]
        return merge_states(assignment, self.responses[representative][query], query)

    def solve(self, mask: int, assignment: tuple[int, ...]) -> dict:  # noqa: C901
        key = mask, assignment
        if key in self.memo:
            return self.memo[key]
        if len(self.nodes) >= 20_000:
            raise TimeoutError("per-carrier state cap")
        node = {"id": len(self.nodes), "mask": mask, "assignment": assignment, "status": "open"}
        self.nodes[node["id"]] = node
        self.emit(dict(node))
        blockers = []
        for query in range(self.n):
            children = self.answers(mask, query)
            certificate = []
            depth = 1
            for child in children:
                if not self.proper(child):
                    blockers.append({"query": query, "child": child, "reason": "nonproper"})
                    break
                merged, reason = self.transition(assignment, child, query)
                if merged is None:
                    certificate.append({"child": child, "reason": reason})
                    continue
                if child == mask and merged == assignment:
                    blockers.append({"query": query, "child": child, "reason": "no_change"})
                    break
                below = self.solve(child, merged)
                if not below["win"]:
                    blockers.append({"query": query, "child": child, "reason": "losing_child", "node": below["id"]})
                    break
                certificate.append({"child": child, "node": below["id"]})
                depth = max(depth, 1 + below["depth"])
            else:
                node.update(status="complete", win=True, query=query, children=certificate, depth=depth)
                self.memo[key] = node
                self.emit(dict(node))
                return node
        node.update(status="complete", win=False, blockers=blockers)
        self.memo[key] = node
        self.emit(dict(node))
        return node

    def replay(self, node: dict, visited: set[int] | None = None) -> None:
        visited = set() if visited is None else visited
        if node["id"] in visited:
            return
        visited.add(node["id"])
        mask, assignment = node["mask"], tuple(node["assignment"])
        check_equal(self.proper(mask), True, "proper game state")
        if node["win"]:
            query = node["query"]
            check_equal({c["child"] for c in node["children"]}, set(self.answers(mask, query)), "all winning answers")
            for item in node["children"]:
                child = item["child"]
                check_equal(self.proper(child), True, "proper winning leaf")
                merged, reason = self.transition(assignment, child, query)
                if "node" not in item:
                    check_equal(merged, None, "terminal rejection")
                    check_equal(reason, item["reason"], "terminal reason")
                else:
                    below = self.nodes[item["node"]]
                    check_equal((below["mask"], tuple(below["assignment"])), (child, merged), "winning successor")
                    check_equal(below["win"], True, "winning child")
                    self.replay(below, visited)
        else:
            check_equal({b["query"] for b in node["blockers"]}, set(range(self.n)), "all losing queries")
            for item in node["blockers"]:
                query, child = item["query"], item["child"]
                if child not in self.answers(mask, query):
                    raise ArithmeticError("nonexistent answer")
                if item["reason"] == "nonproper":
                    check_equal(self.proper(child), False, "reconstruction blocker")
                    continue
                merged, _ = self.transition(assignment, child, query)
                if merged is None:
                    raise ArithmeticError("rejecting answer used as adversary")
                if item["reason"] == "no_change":
                    check_equal((child, merged), (mask, assignment), "no-change blocker")
                else:
                    below = self.nodes[item["node"]]
                    check_equal((below["mask"], tuple(below["assignment"])), (child, merged), "losing successor")
                    check_equal(below["win"], False, "losing child")
                    self.replay(below, visited)


def main() -> int:  # noqa: C901
    run = Run(PREFIX, 120, 128 * 1024**2)
    pairs = csv.writer(run.open("pairs.csv"))
    pairs.writerow(["n", "u", "carrier", "query", "child_mask", "words", "necklaces", "phases", "proper", "outcome"])
    states_out = run.open("states.jsonl")
    cases_out = run.open("cases.jsonl")
    outcomes_out = run.open("outcomes.jsonl")
    try:
        run.tick(True)
        profiles = load_profiles(run)
        words = {key: {p: w for p, w, _ in values} for key, values in profiles.items()}
        source = BASE / "TRA-root-01-witnesses.jsonl"
        check_equal(
            json.loads((BASE / "TRA-root-01-checkpoint.json").read_text())["status"], "complete", "root source complete"
        )
        digest = hashlib.sha256()
        selected = []
        with source.open("rb") as handle:
            for line in handle:
                digest.update(line)
                record = json.loads(line)
                if record["proper"] and record["states"]["retained"]:
                    selected.append(record)
                run.tick()
        check_equal(Counter(r["row"][0] for r in selected), Counter({21: 17, 22: 6}), "all proper survivors")
        run.emit(
            {
                "source": str(source),
                "sha256": digest.hexdigest(),
                "selected": len(selected),
                "tool_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            }
        )
        totals = Counter()
        for initial in selected:
            row = tuple(initial["row"])
            n, u, _ = row
            origin = {"row": row, "carrier": initial["carrier"]}
            run.state.update(phase="initial_carrier", **origin)
            keys, responses = [], []
            for profile, rotation, _ in initial["members"]:
                word = words[row][profile]
                word = word[rotation:] + word[:rotation]
                roots = root_inventory(word, 2**n - 3**u)
                row_keys = [root_key(root) for root in roots]
                row_states = [root_states(root, initial["upper"]) for root in roots]
                check_equal(
                    row_keys[0], (initial["k"], initial["A"], initial["r2"], initial["r3"]), "initial carrier replay"
                )
                if any(s["retained"] > 1 for s in row_states):
                    raise ValueError("singleton-candidate regime failed")
                keys.append(row_keys)
                responses.append(row_states)
                run.tick()
            cases_out.write(
                json.dumps({**origin, "initial": initial, "keys": keys, "responses": responses}, separators=(",", ":"))
                + "\n"
            )

            def emit(record: dict) -> None:
                if record["status"] == "open":
                    run.state["game_states"] = run.state.get("game_states", 0) + 1
                    if run.state["game_states"] > 200_000:
                        raise TimeoutError("total game-state cap")
                states_out.write(json.dumps({**origin, **record}, separators=(",", ":")) + "\n")
                run.tick()

            game = PinnedGame(keys, responses, initial["members"], emit)
            assignment, reason = merge_states((0,) * n, responses[0][0], 0)
            check_equal(reason, "survivor", "initial prefix distinctness control")
            pair_counts = Counter()
            one_query_wins = []
            for query in range(1, n):
                succeeds = True
                for child in game.answers(game.full, query):
                    indices = game.indices(child)
                    proper = game.proper(child)
                    merged, reason = game.transition(assignment, child, query)
                    outcome = reason if proper else "nonproper"
                    succeeds &= proper and merged is None
                    pair_counts[outcome] += 1
                    pairs.writerow(
                        [
                            n,
                            u,
                            initial["carrier"],
                            query,
                            child,
                            len(indices),
                            len({initial["members"][i][0] for i in indices}),
                            len({initial["members"][i][2] for i in indices}),
                            int(proper),
                            outcome,
                        ]
                    )
                    run.state["queries"] += 1
                    run.tick()
                if succeeds:
                    one_query_wins.append(query)
            run.state["phase"] = "policy"
            result = game.solve(game.full, assignment)
            game.replay(result)
            summary = {
                **origin,
                "population": len(initial["members"]),
                "initial_state": initial["states"]["initial"]["first"],
                "pair_counts": dict(pair_counts),
                "one_query_wins": one_query_wins,
                "win": result["win"],
                "chosen_depth": result.get("depth"),
                "states": len(game.nodes),
                "root_node": result["id"],
            }
            outcomes_out.write(json.dumps(summary) + "\n")
            run.emit({"kind": "carrier_complete", **summary})
            totals["win" if result["win"] else "lose"] += 1
            run.state.update(cases_done=sum(totals.values()), outcomes=dict(totals))
            run.tick(True)
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
