import csv
import hashlib
from collections import Counter


def compute_code(row: dict) -> str:
    text = (
        f"{row['prev_code']}|{row['cert_no']}|{row['student_no']}|"
        f"{row['name']}|{row['course']}|{row['issued_on']}"
    )
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:10]


def load_register(csv_path: str = "certificates.csv") -> list[dict]:
    with open(csv_path, mode="r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def evaluate_rows(rows: list[dict]) -> dict[str, dict]:
    results = {}
    for idx, row in enumerate(rows):
        expected_code = compute_code(row)
        expected_prev = "START" if idx == 0 else rows[idx - 1]["code"]

        code_ok = row["code"] == expected_code
        prev_ok = row["prev_code"] == expected_prev

        results[row["cert_no"]] = {
            "row": row,
            "code_ok": code_ok,
            "prev_ok": prev_ok,
            "passed": code_ok and prev_ok,
            "expected_code": expected_code,
            "expected_prev": expected_prev,
        }
    return results


def run_step1(csv_path: str = "certificates.csv") -> None:
    rows = load_register(csv_path)
    results = evaluate_rows(rows)

    bad_codes = [c for c, r in results.items() if not r["code_ok"]]
    bad_prevs = [c for c, r in results.items() if not r["prev_ok"]]

    pair_counts = Counter((r["student_no"], r["course"]) for r in rows)
    duplicate_pairs = [pair for pair, count in pair_counts.items() if count > 1]

    print("1. Certificates where code != contents:", bad_codes)
    print("2. Certificates where prev_code != row above:", bad_prevs)
    print("3. Student+Course pairs with >1 certificate:", len(duplicate_pairs))


if __name__ == "__main__":
    run_step1()

