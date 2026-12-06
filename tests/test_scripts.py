"""Run: python3 -m unittest discover tests"""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import blind  # noqa: E402
import combine  # noqa: E402

EX = ROOT / "examples"


def cands():
    return json.loads((EX / "candidates.json").read_text())["candidates"]


def judges():
    return json.loads((EX / "judges.json").read_text())["judges"]


class BlindTests(unittest.TestCase):
    def test_family_and_author_rules(self):
        key, blind_map = blind.prepare(cands(), judges(), seed=1)
        fam = {j["name"]: j["family"] for j in judges()}
        for judge, ids in key["assignments"].items():
            for cid in ids:
                c = blind_map[cid]
                self.assertNotEqual(c.get("author"), judge)
                if judge != "fresh-claude":
                    self.assertNotEqual(c["family"], fam[judge])
        self.assertEqual(len(key["assignments"]["fresh-claude"]), len(cands()))

    def test_author_never_judges_own_work(self):
        js = judges() + [{"name": "idea-agent-a", "family": "claude", "may_judge_own_family": True}]
        key, blind_map = blind.prepare(cands(), js, seed=1)
        for cid in key["assignments"]["idea-agent-a"]:
            self.assertNotEqual(blind_map[cid]["author"], "idea-agent-a")

    def test_seed_is_deterministic(self):
        k1, _ = blind.prepare(cands(), judges(), seed=7)
        k2, _ = blind.prepare(cands(), judges(), seed=7)
        self.assertEqual(k1, k2)

    def test_unjudgeable_candidate_is_an_error(self):
        only_gpt = [{"name": "g", "family": "gpt"}]
        with self.assertRaises(ValueError):
            blind.prepare([{"source": "X", "family": "gpt", "author": "a", "text": "t"}], only_gpt, seed=1)

    def test_duplicate_sources_rejected(self):
        c = cands() + [dict(cands()[0])]
        with self.assertRaises(ValueError):
            blind.prepare(c, judges(), seed=1)

    def test_judge_files_hide_sources(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            blind.main([str(EX / "candidates.json"), str(EX / "judges.json"), "--out", str(tmp),
                        "--template", str(ROOT / "templates" / "judge-prompt.md")])
            for folder in (tmp / "judges").iterdir():
                text = (folder / "candidates.md").read_text()
                for c in cands():
                    self.assertNotIn(c["author"], text)
                self.assertNotIn("{CONTROL}", (folder / "task.md").read_text())
                self.assertFalse((folder / "key.json").exists())
        finally:
            shutil.rmtree(tmp)


    def test_bad_judge_names_rejected(self):
        for bad in ("panel/.", "../x", "/abs", "", "a b"):
            with self.assertRaises(ValueError, msg=bad):
                blind.prepare(cands(), [{"name": bad, "family": "z"}], seed=1)
        with self.assertRaises(ValueError):
            blind.prepare(cands(), [{"name": "J", "family": "z"}, {"name": "j", "family": "y"}], seed=1)

    def test_flag_must_be_boolean(self):
        with self.assertRaises(ValueError):
            blind.prepare(cands(), [{"name": "j", "family": "claude", "may_judge_own_family": "false"},
                                    {"name": "k", "family": "z"}], seed=1)

    def test_author_required(self):
        c = [{"source": "X", "family": "gpt", "text": "t"}]
        with self.assertRaises(ValueError):
            blind.prepare(c, [{"name": "j", "family": "z"}], seed=1)

    def test_output_folder_must_be_new(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            args = [str(EX / "candidates.json"), str(EX / "judges.json"), "--out", str(tmp)]
            blind.main(args)
            with self.assertRaises(SystemExit):
                blind.main(args + ["--seed", "3"])
        finally:
            shutil.rmtree(tmp)


def key2(*assigned):
    return {"candidates": {c: {"source": c.lower(), "family": "x"} for c in assigned},
            "assignments": {"j": list(assigned)}}


class CombineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        blind.main([str(EX / "candidates.json"), str(EX / "judges.json"), "--out", str(self.tmp)])
        shutil.copy(EX / "answers" / "fresh-claude.md", self.tmp / "judges" / "fresh-claude" / "answer.md")
        shutil.copy(EX / "answers" / "gpt-judge.md", self.tmp / "judges" / "gpt-judge" / "answer.md")
        shutil.copy(EX / "answers" / "gemini-judge.md", self.tmp / "judges" / "gemini-judge" / "answer.md")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_end_to_end(self):
        combine.main([str(self.tmp), "--criteria", "fit,clarity,original"])
        res = json.loads((self.tmp / "admin" / "result.json").read_text())
        ranking = res["ranking"]
        self.assertEqual(len(ranking), 6)
        self.assertTrue(all(r["normalized"] is not None for r in ranking))
        values = [r["normalized"] for r in ranking]
        self.assertEqual(values, sorted(values, reverse=True))
        self.assertEqual(sum(r["above_threshold"] for r in ranking), 3)
        breath = next(r for r in ranking if r["source"] == "L1")
        self.assertEqual(breath["gate_fail"], ["gemini-judge"])
        self.assertTrue((self.tmp / "admin" / "result.md").exists())

    def test_normalization_cancels_harsh_judge(self):
        key = {"candidates": {"C1": {"source": "a", "family": "x"}, "C2": {"source": "b", "family": "x"}},
               "assignments": {"kind": ["C1", "C2"], "harsh": ["C1", "C2"]}}
        answers = {"kind": [{"id": "C1", "total": 10}, {"id": "C2", "total": 8}],
                   "harsh": [{"id": "C1", "total": 3}, {"id": "C2", "total": 1}]}
        res = combine.combine(key, answers, warn=lambda m: None)
        top = res["ranking"][0]
        self.assertEqual(top["id"], "C1")
        self.assertAlmostEqual(top["normalized"], 1.0)

    def test_unassigned_scores_are_ignored(self):
        key = {"candidates": {"C1": {"source": "a", "family": "x"}, "C2": {"source": "b", "family": "y"}},
               "assignments": {"j": ["C1"]}}
        warnings = []
        res = combine.combine(key, {"j": [{"id": "C1", "total": 5}, {"id": "C2", "total": 9}]},
                              warn=warnings.append)
        c2 = next(r for r in res["ranking"] if r["id"] == "C2")
        self.assertIsNone(c2["normalized"])
        self.assertTrue(any("not assigned" in w for w in warnings))

    def test_weights(self):
        key = {"candidates": {"C1": {"source": "a", "family": "x"}}, "assignments": {"j": ["C1"]}}
        res = combine.combine(key, {"j": [{"id": "C1", "a": 2, "b": 3}]}, ["a", "b"], {"b": 2},
                              warn=lambda m: None)
        self.assertEqual(res["ranking"][0]["raw"]["j"], 8.0)

    def test_gate_fail_is_never_above_threshold(self):
        res = combine.combine(key2("C1", "C2", "C3"),
                              {"j": [{"id": "C1", "total": 10, "gate": "fail"},
                                     {"id": "C2", "total": 5, "gate": "pass"},
                                     {"id": "C3", "total": 1}]}, warn=lambda m: None)
        top = res["ranking"][0]
        self.assertEqual((top["id"], top["above_threshold"], top["gate_fail"]), ("C1", False, ["j"]))
        c3 = next(r for r in res["ranking"] if r["id"] == "C3")
        self.assertEqual(c3["gate_missing"], ["j"])

    def test_threshold_is_strictly_above_median(self):
        warnings = []
        res = combine.combine(key2("C1", "C2"), {"j": [{"id": "C1", "total": 5}, {"id": "C2", "total": 5}]},
                              warn=warnings.append)
        self.assertFalse(any(r["above_threshold"] for r in res["ranking"]))
        self.assertTrue(any("do not separate" in w for w in warnings))
        res = combine.combine(key2("C1", "C2", "C3"),
                              {"j": [{"id": "C1", "total": 1}, {"id": "C2", "total": 5}, {"id": "C3", "total": 9}]},
                              warn=lambda m: None)
        self.assertEqual([r["id"] for r in res["ranking"] if r["above_threshold"]], ["C3"])

    def test_close_scores_keep_their_order(self):
        res = combine.combine(key2("C1", "C2", "C3", "C4"),
                              {"j": [{"id": "C1", "total": 1}, {"id": "C2", "total": 5},
                                     {"id": "C3", "total": 5.001}, {"id": "C4", "total": 10}]}, warn=lambda m: None)
        self.assertEqual([r["id"] for r in res["ranking"]], ["C4", "C3", "C2", "C1"])
        self.assertEqual([r["id"] for r in res["ranking"] if r["above_threshold"]], ["C4", "C3"])

    def test_bad_scores_rejected(self):
        for bad in (True, None, "7", float("nan")):
            with self.assertRaises(ValueError, msg=repr(bad)):
                combine.combine(key2("C1"), {"j": [{"id": "C1", "fit": bad}]}, ["fit"], warn=lambda m: None)
        for bad in ("fit=nan", "fit=0", "fit=x"):
            with self.assertRaises(ValueError, msg=bad):
                combine.parse_weights(bad)

    def test_empty_answer_file_is_an_answer(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            (tmp / "answer.json").write_text("[]")
            self.assertEqual(combine.read_answer(tmp), [])
            self.assertIsNone(combine.read_answer(tmp / "missing"))
        finally:
            shutil.rmtree(tmp)

    def test_finds_array_inside_text(self):
        text = 'Notes [not json] here.\n[{"id": "C1", "total": 4}]\nMore [1, 2].'
        self.assertEqual(combine.find_json_array(text), [{"id": "C1", "total": 4}])

    def test_spearman(self):
        self.assertAlmostEqual(combine.spearman([1, 2, 3], [10, 20, 30]), 1.0)
        self.assertAlmostEqual(combine.spearman([1, 2, 3], [3, 2, 1]), -1.0)


if __name__ == "__main__":
    unittest.main()
