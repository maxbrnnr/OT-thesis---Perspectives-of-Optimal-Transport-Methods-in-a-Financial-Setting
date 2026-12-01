from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb

# ---- Data -------------------------------------------------------------
data = {
    "Math": 1804,
    "Physics": 2982,
    "Biology": 4602,
    "Economics": 1130,
    "Engineering": 5835,
    "Chemistry": 1538,
    "Computer science": 909,
}

# Colors follow your legend, slightly refined so they sit well together
colors = {
    "Math": "#F4D35E",              # warm yellow
    "Physics": "#5DADE2",           # sky blue
    "Biology": "#8BC34A",           # fresh green
    "Economics": "#1F4E79",         # deep navy
    "Engineering": "#EE9BB9",       # soft pink
    "Chemistry": "#2E6B34",         # forest green
    "Computer science": "#B5286B",  # magenta
}

# Sort from largest to smallest so the chart reads clockwise by size
items = sorted(data.items(), key=lambda kv: kv[1], reverse=True)
labels = [k for k, _ in items]
values = [v for _, v in items]
wedge_colors = [colors[k] for k in labels]
total = sum(values)


def text_color(hex_color):
    """Dark text on light slices, white text on dark slices."""
    r, g, b = to_rgb(hex_color)
    luminance = 0.299 * r + 0.587 * g + 0.114 * b
    return "#222222" if luminance > 0.6 else "white"


# ---- Plot -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 8), dpi=150)

wedges, texts, autotexts = ax.pie(
    values,
    labels=[f"{name}\n{value:,}" for name, value in items],
    colors=wedge_colors,
    autopct=lambda p: f"{p:.1f}%",
    startangle=90,
    counterclock=False,
    pctdistance=0.75,
    labeldistance=1.1,
    explode=[0.02] * len(values),
    wedgeprops={"edgecolor": "white", "linewidth": 2},
    textprops={"fontsize": 11},
)

for autotext, color in zip(autotexts, wedge_colors):
    autotext.set_color(text_color(color))
    autotext.set_fontweight("bold")
    autotext.set_fontsize(11)

for text in texts:
    text.set_color("#333333")
    text.set_fontweight("medium")


fig.suptitle(
    "Distribution of OT Literature by Field (before 2013)",
    fontsize=18,
    fontweight="bold",
    color="#222222",
    y=0.98,
)
fig.text(
    0.5, 0.925,
    f"Total: {total:,}",
    ha="center",
    fontsize=12,
    color="#555555",
)

ax.axis("equal")
plt.tight_layout(rect=(0, 0, 1, 0.9))
# Save next to this script, whatever folder you run it from
output_path = Path(__file__).resolve().parent / "pie_chart_before.png"
plt.savefig(output_path, bbox_inches="tight", facecolor="white")
print(f"Saved to {output_path}")
plt.show()
