"""Finite-panel sensitivity analyses. Run after core.py. Only standard library required."""
import csv
from collections import Counter, defaultdict
from decimal import Decimal
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent


def grouped(rows, key):
    groups = defaultdict(list)
    for row in rows:
        groups[row[key]].append(row)
    return groups


def point_diff(a, b):
    """Signed benefit of a relative to b on the common endpoint, in percentage points."""
    assert all(a[k] == b[k] for k in ("panel", "type", "direction", "unit"))
    delta = Decimal(a["value"]) - Decimal(b["value"])
    if a["unit"] == "proportion":
        delta *= 100
    else:
        assert a["unit"] == "percent"
    assert a["direction"] in ("higher", "lower")
    return delta if a["direction"] == "higher" else -delta


def credit(delta, threshold):
    if abs(delta) <= threshold:
        return Fraction(1, 2)
    return Fraction(int(delta > 0))


def score_panels(rows, threshold):
    """One credit against every original opponent. Pairwise indifference can be nontransitive."""
    scored = []
    for panel in grouped(rows, "panel").values():
        assert len({r["architecture"] for r in panel}) == len(panel) >= 2
        for r in panel:
            value = mean(credit(point_diff(r, s), threshold) for s in panel if s is not r)
            scored.append(r | {"credit": value})
    return scored


def components(rows):
    neighbors = defaultdict(set)
    for panel in grouped(rows, "panel").values():
        names = {r["architecture"] for r in panel}
        for name in names:
            neighbors[name].update(names - {name})
    labels = {}
    for start in sorted(neighbors):
        if start in labels:
            continue
        pending = [start]
        while pending:
            name = pending.pop()
            if name in labels:
                continue
            labels[name] = start
            pending.extend(neighbors[name] - labels.keys())
    return labels


def summaries(rows, domain_weight=False):
    results = {}
    for name, entries in grouped(rows, "architecture").items():
        assert len(entries) == len({r["type"] for r in entries})
        domains = defaultdict(list)
        for r in entries:
            domains[r["type"][0]].append(r["credit"])
        score = (mean(mean(vals) for vals in domains.values()) if domain_weight
                 else mean(r["credit"] for r in entries))
        results[name] = (len(entries), len({r["paper"] for r in entries}), len(domains), score)
    return results


def scenario(all_rows, subset, strategy, label, threshold=0, domains=False, min_types=1, min_sources=1):
    membership = components(subset)
    values = summaries(score_panels(subset, threshold), domains)
    eligible = {n for n, (nt, ns, _, _) in values.items() if nt >= min_types and ns >= min_sources}
    results = []
    for name in sorted({r["architecture"] for r in all_rows}):
        nt, ns, nd, score = values.get(name, (0, 0, 0, None))
        competitors = [n for n in eligible if membership[n] == membership.get(name)]
        rank = ""
        if name in eligible:
            rank = 1 + sum(values[n][3] > score for n in competitors)
        results.append(dict(strategy=strategy, scenario=label, architecture=name,
                            component_anchor=membership.get(name, ""), participating_types=nt,
                            papers=ns, domains=nd, score=round(float(score), 6) if nt else "",
                            eligible=name in eligible, eligible_in_component=len(competitors),
                            component_rank=rank))
    return results


def scenarios(rows, strategy):
    yield from scenario(rows, rows, strategy, "equal types")
    yield from scenario(rows, rows, strategy, "equal observed domains", domains=True)
    for nt in (2, 3, 4):
        yield from scenario(rows, rows, strategy, f"at least {nt} types", min_types=nt)
    yield from scenario(rows, rows, strategy, "at least 2 types and 2 papers", min_types=2, min_sources=2)
    yield from scenario(rows, [r for r in rows if r["measurement"] == "direct"], strategy, "direct only")
    # Exclude an augmented configuration at its source observation. Recompute the
    # reduced contest, retaining original selected endpoints and all other opponents.
    base_panels = grouped([r for r in rows if "+ RootMem" not in r["configuration"]], "panel")
    base = [r for panel in base_panels.values() if len(panel) >= 2 for r in panel]
    yield from scenario(rows, base, strategy, "exclude RootMem additions")
    yield from scenario(rows, base, strategy, "exclude RootMem additions; at least 2 types and 2 papers",
                        min_types=2, min_sources=2)
    for threshold in (1, 3):
        yield from scenario(rows, rows, strategy, f"ties within {threshold} pp", threshold=threshold)
    for key in ("benchmark", "paper", "cohort"):
        for removed in sorted({r[key] for r in rows}):
            subset = [r for r in rows if r[key] != removed]
            yield from scenario(rows, subset, strategy, f"omit {key}: {removed}")


def shared_support(rows, strategy):
    """Direct repeated matchups. A pair's frontier is defined on its common types only."""
    matchups = defaultdict(list)
    for panel in grouped(rows, "panel").values():
        for a, b in combinations(sorted(panel, key=lambda x: x["architecture"]), 2):
            matchups[a["architecture"], b["architecture"]].append((a, b, point_diff(a, b)))
    for (a, b), entries in sorted(matchups.items()):
        if len(entries) < 2:
            continue
        assert len({r["type"] for r, _, _ in entries}) == len(entries)
        for threshold in (0, 1, 3):
            values = [credit(d, threshold) for _, _, d in entries]
            wins, losses = values.count(1), values.count(0)
            if wins and losses:
                relation = "trade-off"
            elif wins:
                relation = "A dominates"
            elif losses:
                relation = "B dominates"
            else:
                relation = "all within threshold"
            yield dict(strategy=strategy, a=a, b=b, threshold_pp=threshold, relation=relation,
                       wins_a=wins, wins_b=losses, ties=len(values)-wins-losses,
                       common_types=" | ".join(r["type"] for r, _, _ in entries),
                       gaps_a_minus_b_pp=" | ".join(str(d) for _, _, d in entries),
                       paper_count=len({r["paper"] for r, _, _ in entries}),
                       cohort_count=len({r["cohort"] for r, _, _ in entries}),
                       a_configurations=" | ".join(r["configuration"] for r, _, _ in entries),
                       b_configurations=" | ".join(r["configuration"] for _, r, _ in entries))


def block_resampling(rows, strategy):
    """Exact empirical cluster bootstrap distribution conditional on available architecture."""
    cohorts = sorted({r["cohort"] for r in rows})
    k = len(cohorts)
    assert 1 <= k <= 6, "Exact enumeration intended for the small fixed selection"
    by_name = grouped(score_panels(rows, 0), "architecture")
    distributions = {name: Counter() for name in by_name}
    # Enumerate ordered draws; collapse identical block multiplicities for efficiency.
    draws = Counter(tuple(sorted(draw)) for draw in product(cohorts, repeat=k))
    for draw, multiplicity in draws.items():
        counts = Counter(draw)
        for name, entries in by_name.items():
            ntypes = sum(counts[r["cohort"]] for r in entries)
            if ntypes:
                value = sum(r["credit"] * counts[r["cohort"]] for r in entries) / ntypes
                distributions[name][value] += multiplicity
    for name, dist in distributions.items():
        n = dist.total()
        ordered = sorted(dist)
        def percentile(p):
            cumulative = 0
            for value in ordered:
                cumulative += dist[value]
                if cumulative >= p*n:
                    return round(float(value), 6)
        yield dict(strategy=strategy, architecture=name, total_blocks=k,
                   supporting_blocks=len({r["cohort"] for r in by_name[name]}),
                   draws=k**k, evaluable_draws=n, fraction_evaluable=round(n/(k**k), 6),
                   conditional_p05=percentile(Fraction(1,20)), conditional_median=percentile(Fraction(1,2)),
                   conditional_p95=percentile(Fraction(19,20)))


def write(name, rows):
    with (HERE/name).open("w", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    with (HERE/"observations.csv").open(newline="") as data:
        strategies = grouped(csv.DictReader(data), "strategy")
    for name, func in (("sensitivity.csv", scenarios), ("shared_support.csv", shared_support),
                       ("block_stability.csv", block_resampling)):
        write(name, [r for strategy, rows in strategies.items() for r in func(rows, strategy)])


if __name__ == "__main__":
    main()
