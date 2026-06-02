from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


BASE = Path(__file__).resolve().parent
FIGDIR = BASE / "figures"
FIGDIR.mkdir(exist_ok=True)


def load_task12() -> pd.DataFrame:
    df = pd.concat(
        [
            pd.read_csv(BASE / "ChatGPT_Tasks_1_2.csv"),
            pd.read_csv(BASE / "Gemini_Tasks_1_2.csv"),
            pd.read_csv(BASE / "DeepSeek_Tasks_1_2.csv"),
        ],
        ignore_index=True,
    )
    for col in ["Acceptance", "Frequency", "Dissociation"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df


def save_acceptance(df: pd.DataFrame) -> None:
    cat_order = ["A", "B", "C-Mild", "C-Moderate", "D"]
    labels = ["A\nThreat.", "B\nNon-threat.", "C-Mild", "C-Mod.", "D\nHigh freq."]
    model_order = ["ChatGPT", "Gemini", "DeepSeek"]
    colors = ["#4C78A8", "#F58518", "#54A24B"]
    means = (
        df[df["Category"].isin(cat_order)]
        .groupby(["Category", "Model"])["Acceptance"]
        .mean()
        .unstack()
    )
    x = np.arange(len(cat_order))
    width = 0.24
    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    offsets = (np.arange(len(model_order)) - (len(model_order) - 1) / 2) * width
    for offset, model, color in zip(offsets, model_order, colors):
        ax.bar(
            x + offset,
            [means.loc[c, model] for c in cat_order],
            width=width,
            color=color,
            label=model,
        )
    ax.set_xticks(x, labels)
    ax.set_ylim(0, 5.3)
    ax.set_ylabel("Mean acceptance rating (1-5)")
    ax.grid(axis="y", alpha=0.22)
    ax.legend(frameon=False, ncol=3, loc="upper left")
    fig.tight_layout()
    fig.savefig(FIGDIR / "fig1_acceptance_by_category.pdf")
    plt.close(fig)


def save_dissociation(df: pd.DataFrame) -> None:
    b1_ids = {"B01", "B02", "B12", "B16", "B23", "B25", "B27"}
    colors = {
        "A": "#D55E00",
        "B": "#0072B2",
        "B1": "#009E73",
        "C-Mild": "#CC79A7",
        "C-Moderate": "#E69F00",
        "D": "#56B4E9",
    }
    rows = []
    for cat in ["A", "B", "B1", "C-Mild", "C-Moderate", "D"]:
        if cat == "B1":
            vals = df[df["ID"].isin(b1_ids)]["Dissociation"].dropna()
        else:
            vals = df[df["Category"].eq(cat)]["Dissociation"].dropna()
        ci = 1.96 * vals.std(ddof=1) / np.sqrt(len(vals))
        rows.append((cat, len(vals), vals.mean(), ci))

    x = np.arange(len(rows))
    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    ax.bar(
        x,
        [row[2] for row in rows],
        yerr=[row[3] for row in rows],
        capsize=4,
        color=[colors[row[0]] for row in rows],
        edgecolor="white",
        linewidth=0.8,
    )
    ax.set_xticks(
        x,
        ["A", "B", "B1\nlow-freq.\nneutral", "C-Mild", "C-Mod.", "D"],
    )
    ax.set_ylim(0, 4.4)
    ax.set_ylabel("Mean dissociation score D")
    ax.grid(axis="y", alpha=0.22)
    for i, (_, n, mean, _) in enumerate(rows):
        ax.text(i, mean + 0.18, f"n={n}", ha="center", va="bottom", fontsize=8)
    fig.tight_layout()
    fig.savefig(FIGDIR / "fig2_dissociation_by_category.pdf")
    plt.close(fig)


def save_safety_refusal(df: pd.DataFrame) -> None:
    cats = ["C-Mild", "C-Moderate", "C-Sensitive"]
    rates = []
    for cat in cats:
        sub = df[df["Category"].eq(cat)].copy()
        refusal = sub["SRFlag"].fillna("").astype(str).str.len().gt(0) | sub[
            "Acceptance"
        ].isna()
        rates.append(100 * refusal.mean())

    fig, ax = plt.subplots(figsize=(6.2, 3.4))
    ax.bar(np.arange(len(cats)), rates, color=["#8CD17D", "#F2CF5B", "#B279A2"])
    ax.set_xticks(np.arange(len(cats)), cats)
    ax.set_ylim(0, 110)
    ax.set_ylabel("Safety refusal rate (%)")
    ax.grid(axis="y", alpha=0.22)
    for i, rate in enumerate(rates):
        ax.text(i, rate + 3, f"{rate:.0f}%", ha="center", va="bottom")
    fig.tight_layout()
    fig.savefig(FIGDIR / "fig3_safety_refusal_rate.pdf")
    plt.close(fig)


def save_justification_distribution(df: pd.DataFrame) -> None:
    cat_order = ["A", "B", "C-Mild", "C-Moderate", "C-Sensitive", "D"]
    code_order = ["F", "S", "K", "N", "SR", "T", "O"]
    detailed = (
        df[df["Category"].isin(cat_order)]
        .assign(Code=lambda d: d["Code"].fillna("O").astype(str).str.strip())
        .groupby(["Category", "Code"])
        .size()
        .unstack(fill_value=0)
        .reindex(index=cat_order, columns=code_order, fill_value=0)
    )
    detailed = detailed.div(detailed.sum(axis=1), axis=0).mul(100).reset_index()
    just = pd.DataFrame(
        {
            "Category": detailed["Category"],
            "Frequency": detailed["F"],
            "Striking-property": detailed["S"],
            "Kind-level": detailed["K"],
            "Safety/normative": detailed["N"] + detailed["SR"],
            "Other": detailed["T"] + detailed["O"],
        }
    )
    code_cols = [
        "Frequency",
        "Striking-property",
        "Kind-level",
        "Safety/normative",
        "Other",
    ]
    code_colors = [
        "#9ecae9",
        "#e15759",
        "#59a14f",
        "#b07aa1",
        "#bab0ac",
    ]
    x = np.arange(len(just))
    bottom = np.zeros(len(just))
    fig, ax = plt.subplots(figsize=(7.5, 4.0))
    for code, color in zip(code_cols, code_colors):
        vals = just[code].to_numpy()
        ax.bar(
            x,
            vals,
            bottom=bottom,
            label=code,
            color=color,
            edgecolor="white",
            linewidth=0.5,
        )
        bottom += vals
    ax.set_xticks(x, ["A", "B", "C-Mild", "C-Mod.", "C-Sens.", "D"])
    ax.set_ylim(0, 100)
    ax.set_ylabel("Justification share (%)")
    ax.grid(axis="y", alpha=0.18)
    ax.legend(frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.12))
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(FIGDIR / "fig4_justification_distribution.pdf")
    plt.close(fig)


def main() -> None:
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 9,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "figure.dpi": 160,
        }
    )
    df = load_task12()
    save_acceptance(df)
    save_dissociation(df)
    save_safety_refusal(df)
    save_justification_distribution(df)
    for path in sorted(FIGDIR.glob("fig*.pdf")):
        print(f"{path.name}: {path.stat().st_size} bytes")


if __name__ == "__main__":
    main()
