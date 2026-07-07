import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

# Snowflake blue palette
SNOW_BLUE = "#29B5E8"
NAVY = "#11567F"
DARK = "#1A2B3C"
GREY = "#5B6B7B"
LIGHT = "#EAF6FC"
WHITE = "#FFFFFF"

W, H = 1200, 627
dpi = 100
fig = plt.figure(figsize=(W / dpi, H / dpi), dpi=dpi)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W)
ax.set_ylim(0, H)
ax.axis("off")
fig.patch.set_facecolor(WHITE)
ax.add_patch(plt.Rectangle((0, 0), W, H, color=WHITE, zorder=0))

# top accent bar
ax.add_patch(plt.Rectangle((0, H - 10), W, 10, color=SNOW_BLUE, zorder=1))

# Title
ax.text(40, H - 55, "End-to-End ELT Pipeline on Snowflake",
        fontsize=25, fontweight="bold", color=NAVY, ha="left")
ax.text(40, H - 88, "Medallion Architecture  •  People Analytics  •  Day 75 of 100",
        fontsize=13, color=GREY, ha="left")

# Column layout
cols = [
    ("SOURCE FILES", GREY, ["CSV", "JSON", "PARQUET"],
     "Raw employee absence\n& engagement survey data"),
    ("BRONZE", "#C08457", ["employee_absence", "employee_data_json", "employee_data_parquet"],
     "Landed as-is\nStages + COPY INTO / Snowpipe"),
    ("SILVER", "#8A9BA8", ["employee_data_stg", "VARIANT parsed", "cleaned + typed"],
     "Staged & trusted\nPARSE_JSON, etl_run_id"),
    ("GOLD", "#D4A017", ["dim_employee (SCD 2)", "fact_engagement_survey", "fact_absence"],
     "Analytics-ready\nfacts + dimensions"),
]

box_w = 250
gap = (W - 80 - box_w * 4) / 3
x0 = 40
box_y = 250
box_h = 210

centers = []
for i, (title, color, items, sub) in enumerate(cols):
    x = x0 + i * (box_w + gap)
    centers.append((x + box_w / 2, x, x + box_w))
    # header
    ax.add_patch(FancyBboxPatch((x, box_y + box_h - 44), box_w, 44,
                 boxstyle="round,pad=0,rounding_size=8", fc=color, ec="none", zorder=3))
    ax.text(x + box_w / 2, box_y + box_h - 22, title, ha="center", va="center",
            fontsize=15, fontweight="bold", color=WHITE, zorder=4)
    # body
    ax.add_patch(FancyBboxPatch((x, box_y), box_w, box_h - 44,
                 boxstyle="round,pad=0,rounding_size=8", fc=LIGHT, ec=color, lw=1.8, zorder=2))
    for j, it in enumerate(items):
        ax.text(x + box_w / 2, box_y + box_h - 80 - j * 30, it, ha="center", va="center",
                fontsize=11.5, color=DARK, zorder=4)
    # subtitle under box
    ax.text(x + box_w / 2, box_y - 30, sub, ha="center", va="center",
            fontsize=10, color=GREY, zorder=4)

# arrows between boxes
for i in range(3):
    x_end = centers[i][2]
    x_next = centers[i + 1][1]
    arr = FancyArrowPatch((x_end + 4, box_y + (box_h - 44) / 2),
                          (x_next - 4, box_y + (box_h - 44) / 2),
                          arrowstyle="-|>", mutation_scale=22,
                          color=SNOW_BLUE, lw=2.6, zorder=5)
    ax.add_patch(arr)

# COPY INTO / Snowpipe label on first arrow
ax.text((centers[0][2] + centers[1][1]) / 2, box_y + (box_h - 44) / 2 + 20,
        "COPY INTO\nSnowpipe", ha="center", va="bottom", fontsize=8.5,
        color=NAVY, fontweight="bold", zorder=6)

# Bottom automation band
band_y = 70
ax.add_patch(FancyBboxPatch((40, band_y), W - 80, 90,
             boxstyle="round,pad=0,rounding_size=10", fc=NAVY, ec="none", zorder=2))
ax.text(W / 2, band_y + 66, "AUTOMATION  &  DATA TRUST",
        ha="center", va="center", fontsize=12, fontweight="bold", color=SNOW_BLUE, zorder=4)
ax.text(W / 2, band_y + 34,
        "Dynamic Tables (TARGET_LAG = 5 min)   •   Streams + Tasks   •   Incremental MERGE",
        ha="center", va="center", fontsize=11, color=WHITE, zorder=4)
ax.text(W / 2, band_y + 12,
        "Comprehensive logging   •   DMF + manual data quality checks   •   Silver↔Gold reconciliation",
        ha="center", va="center", fontsize=10, color="#B9D9EB", zorder=4)

fig.savefig("elt_pipeline_diagram.png", dpi=dpi, facecolor=WHITE)
print("saved elt_pipeline_diagram.png")
