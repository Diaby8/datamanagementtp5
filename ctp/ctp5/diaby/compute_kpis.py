"""CTP 5 - Ex 4: compute ShopFast's governance scorecard from the weekly snapshots.

Usage: python ctp/ctp5/diaby/compute_kpis.py
Reads  starter/governance_metrics_snapshots.csv
Writes governance_kpis.csv (W43 vs W48 scorecard) and governance_kpis_trend.png (bonus), next to this script
"""
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
SNAPSHOTS = HERE.parents[2] / "starter" / "governance_metrics_snapshots.csv"
OUT_CSV = HERE / "governance_kpis.csv"
OUT_PNG = HERE / "governance_kpis_trend.png"

# kpi, definition, numerator, denominator, target (%), owner who acts when red
KPIS = [
    ("Ownership coverage",
     "% of models with a named owner",
     "models_with_owner", "models_total", 95, "CDO"),
    ("Documentation coverage",
     "% of columns that have a description in the catalog",
     "columns_documented", "columns_total", 90, "Head of Data Governance (data stewards)"),
    ("PII protection",
     "% of PII columns masked for the analyst role",
     "pii_columns_masked_for_analysts", "pii_columns_total", 100, "DPO"),
    ("Quality test pass rate",
     "% of quality tests that pass on the latest run",
     "quality_tests_passing", "quality_tests_total", 95, "Data Engineering lead"),
    ("Timeliness",
     "% of gold loads delivered on time (before 06:00) this week",
     "gold_loads_on_time", "gold_loads_total", 95, "Data Platform lead (custodian)"),
    ("Access review",
     "% of open access grants reviewed in the last 90 days",
     "access_grants_reviewed_last_90d", "open_access_grants", 100, "CISO"),
    ("DSAR on time",
     "% of data subject access requests closed within 30 days (GDPR)",
     "dsar_closed_within_30d", "dsar_received", 100, "DPO"),
]

# One action per RED KPI (owner + date). Filled after reading the W48 values.
ACTIONS = {
    "Timeliness": (
        "Root-cause the late W48 gold load; add a freshness alert at 05:30 and an automatic retry of failed loads",
        "Data Platform lead (custodian)", "2026-12-11"),
    "Access review": (
        "Review the 2 grants not reviewed in 90 days, revoke the unused ones, then schedule a monthly review",
        "CISO", "2026-12-09"),
}


def pct(num: float, den: float) -> float | None:
    return None if den == 0 else round(100 * num / den, 1)


def rag(value: float | None, target: float) -> str:
    if value is None:
        return "N/A"
    if value >= target:
        return "GREEN"
    if value >= target - 10:
        return "AMBER"
    return "RED"


def main() -> None:
    snap = pd.read_csv(SNAPSHOTS).set_index("week")
    w_first, w_last = snap.index[0], snap.index[-1]

    trend = pd.DataFrame({
        name: [pct(snap.at[w, num], snap.at[w, den]) for w in snap.index]
        for name, _, num, den, *_ in KPIS
    }, index=snap.index)

    rows = []
    for name, definition, num, den, target, owner in KPIS:
        v_first, v_last = trend.at[w_first, name], trend.at[w_last, name]
        status = rag(v_last, target)
        action, action_owner, due = ACTIONS.get(name, ("", "", ""))
        if status == "RED" and not action:
            raise SystemExit(f"RED KPI without an action: {name}")
        rows.append({
            "kpi": name,
            "definition_plain_words": definition,
            "formula_from_snapshots": f"{num} / {den}",
            "target": f"{target}%",
            "owner_who_acts_when_red": owner,
            "value_W43": f"{v_first}% ({snap.at[w_first, num]}/{snap.at[w_first, den]})",
            "value_W48": f"{v_last}% ({snap.at[w_last, num]}/{snap.at[w_last, den]})",
            "status_RAG": status,
            "trend_W43_to_W48": " -> ".join("n/a" if v is None else f"{v:g}" for v in trend[name]),
            "action_if_red": action,
            "action_owner": action_owner,
            "action_due": due,
        })

    scorecard = pd.DataFrame(rows)
    scorecard.to_csv(OUT_CSV, index=False, encoding="utf-8")
    print(scorecard[["kpi", "target", "value_W43", "value_W48", "status_RAG"]].to_string(index=False))
    plot_trend(trend, {k[0]: k[4] for k in KPIS}, scorecard.set_index("kpi")["status_RAG"])


def plot_trend(trend: pd.DataFrame, targets: dict, status: pd.Series) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    ink, ink2, grid, line = "#191919", "#666666", "#e6e6e6", "#257de0"
    status_color = {"GREEN": "#0aac23", "AMBER": "#fbb315", "RED": "#dc3c3d", "N/A": "#999999"}
    status_icon = {"GREEN": "✓", "AMBER": "!", "RED": "✕", "N/A": "–"}
    weeks = [w.split("-")[1] for w in trend.index]
    x = range(len(weeks))

    fig, axes = plt.subplots(2, 4, figsize=(15, 7.2), sharey=True)
    for ax, name in zip(axes.flat, trend.columns):
        s = trend[name]
        ax.axhline(targets[name], color=ink2, lw=1, ls=(0, (4, 3)), zorder=1)
        ax.text(0, targets[name] + 2, f"target {targets[name]}%",
                ha="left", va="bottom", fontsize=8, color=ink2)
        ax.plot(x, s, color=line, lw=2, zorder=2)
        ax.plot(x, s, "o", ms=6, color=line, mec="white", mew=1.5, zorder=3)
        for i in (0, len(weeks) - 1):
            if pd.notna(s.iloc[i]):
                ax.annotate(f"{s.iloc[i]:g}%", (i, s.iloc[i]), textcoords="offset points",
                            xytext=(0, -14 if s.iloc[i] > 85 else 8), ha="center", fontsize=9, color=ink)
        st = status[name]
        ax.set_title(name, loc="left", fontsize=11, color=ink, fontweight="bold")
        ax.text(1.0, 1.02, f"{status_icon[st]} {st}", transform=ax.transAxes, ha="right", va="bottom",
                fontsize=9, color=ink, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.25", fc=status_color[st], ec="none", alpha=0.35))
        ax.set_xticks(list(x), weeks, fontsize=8, color=ink2)
        ax.set_ylim(-5, 112)
        ax.set_yticks([0, 25, 50, 75, 100])
        ax.tick_params(colors=ink2, labelsize=8, length=0)
        ax.grid(axis="y", color=grid, lw=0.8)
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.spines["bottom"].set_color(grid)
    axes.flat[-1].axis("off")
    axes.flat[-1].text(0, 0.5,
                       "Governance KPIs, % per week\n2026-W43 → 2026-W48\n\n"
                       "Blue line: KPI value\nDashed line: target\n"
                       "Status at W48: GREEN ≥ target,\nAMBER within 10 points, RED below.\n\n"
                       "Source: governance_metrics_snapshots.csv\n"
                       "DSAR: 0 requests in W44 and W47 (no value).",
                       fontsize=9, color=ink2, va="center")
    fig.suptitle("ShopFast governance scorecard: 6-week trend", x=0.01, ha="left",
                 fontsize=15, color=ink, fontweight="bold")
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(OUT_PNG, dpi=150, facecolor="white")
    print(f"\nWrote {OUT_CSV.name} and {OUT_PNG.name}")


if __name__ == "__main__":
    main()
