from pathlib import Path
import pandas as pd

project_folder = Path(__file__).resolve().parent
file_path = project_folder / "data" / "processed_1m" / "tracks_cleaned.csv"

songs = pd.read_csv(
    file_path,
    usecols=["track_id", "track_name", "artists", "track_genre"]
)

def search_songs(title_query, artist_query, genre_query=""):
    # start with full catalogue, then apply filters
    matches = songs

    # keeps songs whose title contains the searched text
    if title_query:
        matches = matches[

            # adapted from "pandas.Series.str.contains" (pandas documentation)
            # https://pandas.pydata.org/docs/reference/api/pandas.Series.str.contains.html

            matches["track_name"].str.contains(
                title_query,
                # ignore letter case and exclude any missing values
                case=False,
                regex=False,
                na=False,
            )
        ]

    if artist_query:
        # applying the artist filter
        matches = matches[
            matches["artists"].str.contains(
                artist_query,
                case=False,
                regex=False,
                na=False,
            )
        ]
    if genre_query:
        # if selected, require an exact genre match
        matches = matches[matches["track_genre"] == genre_query]
        # returns at most 20 songs
    return matches.head(20)

def track_exists(track_id):
    return track_id in songs["track_id"].values

def get_rated_songs(user_ratings):
    rating_by_track = {
        row["track_id"]: row["rating"]
        for row in user_ratings
    }

    selected = songs[
    songs["track_id"].isin(rating_by_track)
    ].copy()

    selected["rating"] = selected["track_id"].map(rating_by_track)

    return selected.to_dict(orient="records")

def get_recommendation_details(scored_tracks):
    details = scored_tracks.merge(
        songs,
        on="track_id",
        how="left",
        sort=False,
        validate="one_to_one",
    )

    return details.to_dict(orient="records")

def select_diverse_recommendations(recommendations, limit=10):
    selected = []
    # track how many selected songs share each artist label
    artist_counts = {}
    for song in recommendations:
        artist = song["artists"]
        count = artist_counts.get(artist, 0)

        # skip song if artist label appeared twice already
        if count >= 2:
            continue

        # add song to list and increase specific artist's count by 1
        selected.append(song)
        artist_counts[artist] = count + 1

        # stop process once limit has reached
        if len(selected) >= limit:
            break

    return selected

available_genres = sorted(
    songs["track_genre"].dropna().unique().tolist()
)