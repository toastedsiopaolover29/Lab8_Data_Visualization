# ==================================================
# Additional Exercise 1
# Identify Longest Tracks
# ==================================================

import pandas as pd
import matplotlib.pyplot as plt

# Student info
student_name = "Ayden"
student_id = "TUPM-26-3506"

# Generate custom color from ID
id_num = int(student_id[-3:])

color_bar = (
    f"#{(id_num * 7) % 256:02x}"
    f"{(id_num * 3) % 256:02x}"
    f"{(id_num * 5) % 256:02x}"
)

# Load dataset
df = pd.read_csv(
    "./spotify_dataset/spotify_top_1000_tracks.csv"
)

# Find longest songs
top_10_longest = (
    df.sort_values(
        by="duration_min",
        ascending=False
    )
    .head(10)
)

print("\nTOP 10 LONGEST TRACKS\n")

print(
    top_10_longest[
        ["track_name", "artist", "duration_min"]
    ]
)

# Visualization
plt.figure(figsize=(10, 6))

plt.barh(
    top_10_longest["track_name"],
    top_10_longest["duration_min"],
    color=color_bar
)

plt.title(
    f"{student_name} ({student_id})\n"
    "Top 10 Longest Tracks"
)

plt.xlabel("Duration (minutes)")
plt.ylabel("Track Name")

plt.tight_layout()
plt.show()
