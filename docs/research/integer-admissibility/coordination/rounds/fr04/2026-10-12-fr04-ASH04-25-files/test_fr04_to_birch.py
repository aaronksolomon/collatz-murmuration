"""Deterministic BIRCH adapter fixtures, without licensed samples/search."""
from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest

from fr04_to_birch import convert
from fr04_replay import direct_step


def write_lines(path: Path, events: list[dict]) -> None:
    path.write_text("".join(json.dumps(e) + "\n" for e in events), encoding="utf-8")


class AdapterTests(unittest.TestCase):
    def test_exact_step_schema_and_absent_global_claim(self) -> None:
        x=27
        y,e=direct_step(x)
        events=[{"type":"seed_begin","attempt":0,"epoch":0,"seed":str(x),
                 "authority":"necessary_only_development"},
                {"type":"chunk","attempt":0,"epoch":0,"start_phase":0,
                 "start_integer":str(x),"start_B":0,"exponents":[e]},
                {"type":"seed_end","attempt":0,"epoch":0,"steps":1,
                 "reason":"horizon_censored"}]
        with tempfile.TemporaryDirectory() as temp:
            inp=Path(temp)/"events.jsonl"
            out=Path(temp)/"adapted"
            write_lines(inp,events)
            r=convert(inp,out)
            self.assertEqual(len(r["trace_documents"]),1)
            a=json.loads((out/"attempt-000000-epoch-0000.json").read_text())
            self.assertEqual(a["steps"],[{"t":0,"x":"27","e":e,"next_x":str(y)}])
            self.assertEqual(a["start_phase"],0)
            self.assertEqual(a["original_ARR_selected"],"UNOBSERVED")
            self.assertFalse(a["license_verified_by_code"])
            self.assertEqual(a["checkpoint"]["committed_steps"],1)
            self.assertEqual(convert(inp,out),r)

    def test_interrupted_and_restarted_epochs_are_separate(self) -> None:
        events=[{"type":"seed_begin","attempt":0,"epoch":0,"seed":"27",
                 "authority":"necessary_only_development"},
                {"type":"chunk","attempt":0,"epoch":0,"start_phase":0,
                 "start_integer":"27","start_B":0,"exponents":[1]},
                {"type":"run_session","development":True},
                {"type":"seed_begin","attempt":0,"epoch":1,"seed":"27",
                 "authority":"necessary_only_development"},
                {"type":"chunk","attempt":0,"epoch":1,"start_phase":0,
                 "start_integer":"27","start_B":0,"exponents":[1,2,1]},
                {"type":"seed_end","attempt":0,"epoch":1,"steps":3,
                 "reason":"horizon_censored"}]
        # 27 first three exponent letters are [1,2,1].
        with tempfile.TemporaryDirectory() as temp:
            inp=Path(temp)/"events.jsonl"
            out=Path(temp)/"adapted"
            write_lines(inp,events)
            result=convert(inp,out)
            self.assertEqual([a["observed_steps"] for a in result["trace_documents"]],[1,3])
            self.assertEqual(result["trace_documents"][0]["status"],
                             "INTERRUPTED_OR_RESUMED_UNFINISHED_EPOCH")

    def test_reject_tampered_chunk_and_rejected_seed_accounting(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            inp=Path(temp)/"events.jsonl"
            out=Path(temp)/"adapted"
            write_lines(inp,[{"type":"seed_rejected","attempt":0,"seed":"59",
                              "reason":"duplicate_cross_stratum","stratum":"test"}])
            r=convert(inp,out)
            self.assertEqual(len(r["rejected_before_trace"]),1)
            self.assertEqual(len(r["trace_documents"]),0)
        with tempfile.TemporaryDirectory() as temp:
            inp=Path(temp)/"events.jsonl"
            write_lines(inp,[{"type":"seed_begin","attempt":0,"epoch":0,
                             "seed":"27","authority":"necessary_only_development"},
                             {"type":"chunk","attempt":0,"epoch":0,"start_phase":0,
                              "start_integer":"27","start_B":0,"exponents":[2]}])
            with self.assertRaisesRegex(ValueError,"false odd-to-odd exponent"):
                convert(inp,Path(temp)/"adapted")


if __name__ == "__main__":
    unittest.main()
