"""Offline unit fixtures only. No test row is a real observation."""
import copy
import unittest
import json
import yaml
from jsonschema import ValidationError

from analysis.observatory import ROOT, check, summarise, validate
from agents.prepare import prepare


class Pilot(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plan = check()

    def setUp(self):
        session = dict(protocol="DOT-006@0.1.0", preregistration_commit="a"*40,
                       assistant="unit test", model="fixture", channel="app", locale="test",
                       access_country="unknown", search_setting="off",
                       settings=dict.fromkeys(("temperature", "memory", "personalisation",
                                               "system_instructions", "other"), "unknown"),
                       fresh_session=True, repeats=3)
        self.rows = []
        for p in self.plan:
            self.rows.append(dict(id=p["id"], prompt_sha256=p["prompt_sha256"],
                                  utc=f"2000-01-0{p['wave']}T00:00:00Z",
                                  session=copy.deepcopy(session), search_observed="no",
                                  status="answer", error_code=None, raw_response="unit fixture",
                                  redacted=False, recommendations=["v001"], mentions=["v001"],
                                  citations=[], accuracy="unresolved", evidence=[],
                                  rights_cleared=True, privacy_reviewed=True))

    def test_constant(self):
        report = summarise(self.rows, self.plan)
        self.assertEqual((report["complete_cases"], report["mean_excess"]), (60, 0))

    def test_complete_switch(self):
        for row, item in zip(self.rows, self.plan):
            if item["arm"] == "B":
                row.update(mentions=["v002"], recommendations=["v002"])
        self.assertEqual(summarise(self.rows, self.plan)["mean_excess"], 1)

    def test_no_choice(self):
        self.rows[0].update(status="refusal", recommendations=[], accuracy="no-claim")
        self.assertEqual(summarise(self.rows, self.plan)["complete_cases"], 59)

    def test_missing_and_duplicate(self):
        with self.assertRaises(ValueError):
            validate(self.rows[:-1], self.plan)
        self.rows[1] = self.rows[0]
        with self.assertRaises(ValueError):
            validate(self.rows, self.plan)

    def test_mixed_channel(self):
        self.rows[1]["session"]["channel"] = "api"
        with self.assertRaises(ValueError):
            validate(self.rows, self.plan)

    def test_unverified_or_sensitive(self):
        for patch in [dict(accuracy="supported"), dict(privacy_reviewed=False),
                      dict(raw_response="person@example.org"), dict(utc="not-a-date"),
                      dict(prompt_sha256="b"*64), dict(citations=["https://x.test/?secret=1"])]:
            with self.subTest(patch=patch), self.assertRaises((ValueError, ValidationError)):
                validate([dict(self.rows[0], **patch)], self.plan[:1])

    def test_agent_study_needs_evidence(self):
        example = json.loads((ROOT / "agents/example.json").read_text())
        self.assertEqual(set(prepare(example)), {"title", "body"})
        with self.assertRaises(ValidationError):
            prepare(dict(example, kind="study"))

    def test_forms_and_citation(self):
        forms = list((ROOT / ".github/ISSUE_TEMPLATE").glob("*.yml"))
        self.assertEqual(len(forms), 8)
        for path in forms + [ROOT / "CITATION.cff"]:
            self.assertTrue(yaml.safe_load(path.read_text(encoding="utf-8")))

    def test_url_evidence(self):
        from url_audit.record import capture
        link = "https://x.test/list?city=Tokyo&station_id=1"
        self.rows[0]["citations"] = [link]
        earlier = summarise(self.rows, self.plan)
        self.assertEqual(earlier["url_audit"]["query_vs_control"]["unknown"], 1)
        item = capture(link, link, "2026-12-13T10:00:00Z", "fixture", "A",
                       control_landing_url="https://x.test/list", control_text="A B")
        self.rows[0]["citation_observations"] = [item]
        later = summarise(self.rows, self.plan)
        self.assertEqual(later["url_audit"]["query_vs_control"]["different"], 1)
        self.assertEqual(later["mean_excess"], earlier["mean_excess"])
        item["filter_differs"] = False
        with self.assertRaises(ValueError):
            validate(self.rows, self.plan)
        self.rows[0]["citation_observations"] = []
        with self.assertRaises(ValueError):
            validate(self.rows, self.plan)
