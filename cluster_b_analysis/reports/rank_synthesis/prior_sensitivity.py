"""One-block penalized Bradley–Terry illustration for the isolated write pair.

One concordant cohort contributes one directional outcome. The prior is on the
ability contrast itself. The resulting inverse logits illustrate prior leverage.
"""
from math import exp
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent


def penalized_contrast(scale):
    # The log posterior is strictly concave. For one win, the root of
    # 1/(1+exp(delta)) - delta/scale**2 lies between zero and scale**2.
    low, high = 0.0, scale**2
    for _ in range(80):
        mid = (low + high) / 2
        if 1 / (1 + exp(mid)) > mid / scale**2:
            low = mid
        else:
            high = mid
    return (low + high) / 2


def main():
    with (HERE / "pairs.csv").open() as stream:
        row, = [r for r in csv.DictReader(stream) if
                (r["strategy"], r["a"], r["b"]) == ("Maximum architectures", "MEM1", "MemAgent")]
    assert (row["losses"], row["wins"], row["ties"], row["cohorts"]) == ("2", "0", "0", "1")
    with (HERE / "prior_sensitivity.csv").open("w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["contrast", "observed_blocks", "prior_sd", "MAP_contrast", "inverse_logit_at_MAP"])
        for scale in (.5, 1.5, 4):
            delta = penalized_contrast(scale)
            writer.writerow(["MemAgent over MEM1", 1, scale, delta, 1/(1+exp(-delta))])


if __name__ == "__main__":
    main()
