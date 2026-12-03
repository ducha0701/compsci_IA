from pathlib import Path
import pandas as pd

project_folder = Path(__file__).resolve().parent.parent
songs = pd.read_csv(
    project_folder / "data" / "processed_1m" / "tracks_cleaned.csv"
)

for artist in ["Playboi Carti", "EST Gee", "Eminem", "Drake"]:
    matches = songs[
        songs["artists"].str.casefold() == artist.casefold()
    ]

    # adapted from "pandas.Series.value_counts" (pandas 3.1.2 documentation)
    # https://pandas.pydata.org/docs/reference/api/pandas.Series.value_counts.html
    print(f"\nGENRE LABEL COUNTS: {artist}")
    print(matches["track_genre"].value_counts().to_string())

    