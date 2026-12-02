# ==================================================
# Additional Exercise 2
# Song Release Trend
# ==================================================

import pandas as pd
import matplotlib.pyplot as plt

# Student info
student_name = "Ayden"
student_id = "TUPM-26-3506"

id_num = int(student_id[-3:])

# Personalized colors
color_bar = (
    f"#{(id_num * 7) % 256:02x}"
    f"{(id_num * 3) % 256:02x}"
    f"{(id_num * 5) % 256:02x}"
)

color_line = (
    f"#{(id_num * 2) % 256:02x}"
    f"{(id_num * 9) % 256:02x}"
    f"{(id_num * 4) % 256:02x}"
)

# Load dataset
df = pd.read_csv(
    "./spotify_dataset/spotify_top_1000_tracks.csv"
)

# Convert date column
df["release_date"] = pd.to_datetime(
    df["release_date"],
    errors="coerce"
)

df["year"] = df["release_date"].dt.year

# Songs released per year
songs_per_year = (
    df.groupby("year")
      .size()
      .sort_index()
)

# Running total
cumulative_count = (
    songs_per_year.cumsum()
)

fig, ax1 = plt.subplots(
    figsize=(12, 6)
)

# Bar chart
ax1.bar(
    songs_per_year.index,
    songs_per_year.values,
    color=color_bar,
    alpha=0.7
)

ax1.set_xlabel("Year")
ax1.set_ylabel("Songs Released")

# Line chart
ax2 = ax1.twinx()

ax2.plot(
    cumulative_count.index,
    cumulative_count.values,
    color=color_line,
    linewidth=2,
    marker="o"
)

ax2.set_ylabel("Cumulative Songs")

plt.title(
    f"{student_name} ({student_id})\n"
    "Song Release Trend"
)

plt.tight_layout()
plt.show()
