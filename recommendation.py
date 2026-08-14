import pandas as pd

# LOAD THE DATASET
movies = pd.read_csv("data/movies.csv")

# PROGRAM TITLE
print("===================================")
print("   AI MOVIE RECOMMENDATION SYSTEM")
print("===================================")

# GET USER PREFERENCES

print("\nChoose your preferences:")

genre = input(
    "Favorite genre "
    "(Sci-Fi, Romance, Comedy, Horror, Thriller, Fantasy): "
)

language = input(
    "Preferred language "
    "(English, Korean, Japanese): "
)

mood = input(
    "Preferred mood "
    "(Exciting, Romantic, Funny, Scary, Relaxing): "
)


# CLEAN USER INPUT

genre = genre.strip().lower()
language = language.strip().lower()
mood = mood.strip().lower()


# CALCULATE MATCH SCORE

def calculate_score(movie):

    score = 0

    # Check genre
    if movie["genre"].lower() == genre:
        score += 1

    # Check language
    if movie["language"].lower() == language:
        score += 1

    # Check mood
    if movie["mood"].lower() == mood:
        score += 1

    return score


# APPLY RECOMMENDATION LOGIC
movies["score"] = movies.apply(
    calculate_score,
    axis=1
)


# SORT MOVIES BY MATCH SCORE

recommendations = movies.sort_values(
    by="score",
    ascending=False
)


# DISPLAY RECOMMENDATIONS

print("\n===================================")
print("        RECOMMENDED MOVIES")
print("===================================")

shown = 0


for _, movie in recommendations.iterrows():

    # Only recommend movies with at least
    # 2 matching preferences
    if movie["score"] >= 2:

        # Give the recommendation a label
        if movie["score"] == 3:
            recommendation_type = "Strong Recommendation"
        else:
            recommendation_type = "Good Recommendation"

        print(f"\nMovie: {movie['title']}")
        print(f"Genre: {movie['genre']}")
        print(f"Language: {movie['language']}")
        print(f"Mood: {movie['mood']}")
        print(f"Match Score: {movie['score']}/3")
        print(f"Recommendation: {recommendation_type}")

        shown += 1

    # Display a maximum of 5 recommendations
    if shown == 5:
        break


# IF NO MATCHING MOVIES ARE FOUND

if shown == 0:
    print("\nSorry, no strong matching movies were found.")