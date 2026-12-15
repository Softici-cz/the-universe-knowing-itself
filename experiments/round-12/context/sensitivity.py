"""Exploratory extension. Past calibration accuracy differs from target validity."""
from experiment import F, V, comb, explicit, group_by_evidence, hit_mass, learned_follow_rate, save


def main():
    hist = group_by_evidence()
    total = 2 * 16 * comb(31, 3)
    rows = []
    for current in V:
        for past in V:
            trust = learned_follow_rate(past)
            old, extra = F(0), F(0)
            for (a, b), n in hist.items():
                parent = hit_mass(a, b, current, "follow", trust)
                # Independent check on the grouped result.
                a1, b1 = (a - 1, b) if a else (a, b - 1)
                new = hit_mass(a1, b1, current, "calibrate", trust)
                assert new == explicit(a, b, current, "calibrate", trust)[1]
                old += n * parent / total
                extra += n * new / total
            result = extra / (1 - old)
            rows.append([str(current), str(past), str(result), f"{100 * float(result):.6f}"])
    save("sensitivity.csv",
         ["current_validity", "past_validity", "success_given_failure", "success_given_failure_pct"],
         rows)
    print("Sensitivity check passed.")


if __name__ == "__main__":
    main()
