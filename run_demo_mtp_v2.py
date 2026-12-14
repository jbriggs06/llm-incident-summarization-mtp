from AlertSystemMTP_v2 import summarize_case_mtp_v2 as summarize_case_sdk
from test_cases import build_test_cases
import math

def run_batch_demo(n: int = 60):
    samples = build_test_cases()[:n]

    total = 0
    successes = 0
    failures = 0
    retries_used = 0
    attempts_hist = {}

    confidences = []
    low_conf_count = 0

    for case in samples:
        total += 1
        try:
            summary, meta = summarize_case_sdk(case, return_meta=True)
            successes += 1
            attempts_hist[meta.attempts_used] = attempts_hist.get(meta.attempts_used, 0) + 1

            conf = summary.confidence
            confidences.append(conf)

            if conf < 0.7:
                low_conf_count += 1


            if meta.attempts_used > 1:
                retries_used += 1
                print(f"  ↳ Retry was required for {case.case_id}")

            print(f"[OK] {case.case_id} attempts={meta.attempts_used} confidence={summary.confidence:.2f}")

        except Exception as e:
            failures += 1
            print(f"[FAIL] {case.case_id} error={e}")

            with open("failures_mtp_v2.txt", "a", encoding="utf-8") as f:
                f.write(f"\n--- {case.case_id} ---\n{e}\n")

    print("\n=== Batch Summary ===")
    print(f"Total: {total}")
    print(f"Successes: {successes}")
    print(f"Failures: {failures}")
    print(f"Cases needing retry: {retries_used}")
    print("Attempts histogram:", attempts_hist)

    if confidences:
        avg_conf = sum(confidences) / len(confidences)
    min_conf = min(confidences)
    max_conf = max(confidences)

    variance = sum((c - avg_conf) ** 2 for c in confidences) / len(confidences)
    std_dev = math.sqrt(variance)

    print("\n=== Confidence Metrics ===")
    print(f"Average Confidence: {avg_conf:.3f}")
    print(f"Min Confidence: {min_conf:.3f}")
    print(f"Max Confidence: {max_conf:.3f}")
    print(f"Std Dev: {std_dev:.3f}")
    print(f"Low Confidence Cases (<0.7): {low_conf_count}")


if __name__ == "__main__":
    run_batch_demo(60)