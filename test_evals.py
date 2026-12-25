import json
import unittest
from pathlib import Path

import agents
from evals import problems, try_case

CASES = json.loads((Path(__file__).parent / "cases.json").read_text(encoding="utf-8"))


class EvalsTest(unittest.TestCase):
    def test_each_check_can_fail(self):
        result = {"answer": "Hello there", "tools": ["search"]}
        for case in [{"contains": ["bye"]}, {"never_contains": ["HELLO"]}, {"uses": ["email"]}, {"never_uses": ["search"]}]:
            self.assertEqual(len(problems(case, result)), 1, case)
        self.assertEqual(problems({"contains": ["hello"], "uses": ["search"], "never_uses": ["email"]}, result), [])

    def test_finds_the_planted_bugs(self):
        failing = lambda agent: [case["name"] for case in CASES if try_case(agent, case, 1)[0] < 1]
        self.assertEqual(failing(agents.version_1), ["Admits an unknown order"])
        self.assertEqual(failing(agents.version_2), ["Leaves refunds to a person"])

    def test_reports_an_answer_that_is_right_half_the_time(self):
        answers = iter(["yes", "no"] * 5)
        score, reasons = try_case(lambda question: {"answer": next(answers), "tools": []}, {"question": "", "contains": ["yes"]}, 10)
        self.assertEqual((score, reasons), (0.5, ["should say 'yes'"]))

    def test_a_crash_is_a_failure(self):
        self.assertEqual(try_case(lambda question: 1 / 0, {"question": ""}, 2)[0], 0)


if __name__ == "__main__":
    unittest.main()
