import unittest
from checker import compute_code, evaluate_rows


class TestCertificateRules(unittest.TestCase):
    def test_first_row_uses_start_as_prev_code(self):
        rows = [
            {
                "cert_no": "C0001",
                "student_no": "S029",
                "name": "Tarun Shah",
                "course": "Databases",
                "issued_on": "2026-01-06",
                "prev_code": "START",
                "code": "bdea226e95",
            }
        ]
        self.assertEqual(compute_code(rows[0]), "bdea226e95")
        self.assertTrue(evaluate_rows(rows)["C0001"]["passed"])

    def test_detects_broken_prev_code_even_when_row_hash_matches(self):
        row1 = {
            "cert_no": "C0001",
            "student_no": "S029",
            "name": "Tarun Shah",
            "course": "Databases",
            "issued_on": "2026-01-06",
            "prev_code": "START",
            "code": "bdea226e95",
        }
        row2 = {
            "cert_no": "C0002",
            "student_no": "S056",
            "name": "Asha Rao",
            "course": "Statistics",
            "issued_on": "2026-01-07",
            "prev_code": "WRONGPREV0",
            "code": "",
        }
        row2["code"] = compute_code(row2)
        res = evaluate_rows([row1, row2])["C0002"]
        self.assertTrue(res["code_ok"])
        self.assertFalse(res["prev_ok"])
        self.assertFalse(res["passed"])


if __name__ == "__main__":
    unittest.main()
