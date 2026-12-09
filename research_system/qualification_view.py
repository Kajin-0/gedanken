"""Advisory views over recorded claim scores; never a scientific gate verdict."""
from collections import Counter


def qualification_view(nodes, campaigns, blocked):
    """Keep mature candidates visible; local handoffs and exact evidence control."""
    review, excluded, coverage = [], [], []
    by_campaign = {i: Counter() for i in campaigns}
    for i, n in sorted(nodes.items()):
        s = n.get("significance", {})
        a = n.get("assessment", {})
        potential, achieved = s.get("potential"), s.get("achieved")
        maturity, novelty = a.get("maturity"), a.get("novelty_evidence")
        counts = by_campaign[n["campaign"]]
        counts["claims"] += 1
        if potential is None or potential < 4:
            continue
        counts["high"] += 1
        if maturity is None or maturity < 4:
            continue
        counts["high_mature"] += 1
        if maturity >= 5:
            counts["high_m5"] += 1
        if novelty is not None and novelty >= 3:
            counts["high_mature_n3"] += 1
        row = dict(id=i, campaign=n["campaign"], source=n["source"],
                   potential=potential, achieved=achieved, maturity=maturity,
                   novelty=novelty)
        reasons = []
        if i in blocked or n["status"] in {"invalidated", "superseded"}:
            reasons.append("blocked_dependency_or_status")
        if campaigns[n["campaign"]]["status"] != "explore":
            reasons.append("campaign_not_eligible")
        if novelty == 0:
            reasons.append("recorded_priority_collision_or_known")
        if reasons:
            excluded.append(dict(row, reasons=reasons))
            counts["high_mature_excluded"] += 1
            continue
        if maturity < 5:
            reasons.append("stronger_verification_review")
        if novelty is None or novelty < 3:
            reasons.append("closest_priority_review")
        if achieved is None:
            reasons.append("achieved_significance_unknown")
        elif achieved < 4:
            reasons.append("below_flagship_achieved_target")
        if not reasons:
            reasons.append("inspect_exact_qualification_packet")
        review.append(dict(row, reasons=reasons))
        counts["high_mature_review"] += 1
    for i, counts in sorted(by_campaign.items()):
        coverage.append(dict(campaign=i, indexed_status=campaigns[i]["status"],
                             **{k: counts[k] for k in ("claims", "high", "high_mature", "high_m5",
                                   "high_mature_n3", "high_mature_excluded", "high_mature_review")}))
    return dict(scope="Recorded scores only; no graduation, independence, gate pass or manuscript readiness inferred. Check live handoff and pinned packet; reuse unchanged audits.",
                review=review, excluded=excluded, coverage=coverage,
                reason_counts=dict(sorted(Counter(r for row in review for r in row["reasons"]).items())))


def compare_snapshots(before, after):
    """Recorded changes only, not a complete scientific history or new discoveries."""
    def rows(view):
        q = view["qualification"]
        return {r["id"]: (kind, r) for kind in ("review", "excluded") for r in q[kind]}

    def obligations(view):
        return {o["id"]: o for q in view["questions"] for o in q["obligations"]}

    def changed(old, new):
        return dict(added=sorted(new.keys() - old.keys()),
                    absent=sorted(old.keys() - new.keys()),
                    changed=sorted(i for i in old.keys() & new.keys() if old[i] != new[i]))

    old, new = obligations(before), obligations(after)
    transitions = [dict(id=i, before=old[i]["status"], after=new[i]["status"])
                   for i in sorted(old.keys() & new.keys()) if old[i]["status"] != new[i]["status"]]
    return dict(scope="Difference between supplied indexed snapshots; absence may mean coverage change, not refutation. No scientific judgment inferred.",
                counts={k: after["counts"][k] - before["counts"][k]
                        for k in sorted(before["counts"].keys() & after["counts"].keys())},
                qualification=changed(rows(before), rows(after)),
                obligations=changed(old, new), obligation_status_transitions=transitions)
