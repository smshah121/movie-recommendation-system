import csv


movies = []

try:
    with open("movies.csv", mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["rating"] = float(row["rating"].strip())
            row["genre"]  = row["genre"].strip()
            row["title"]  = row["title"].strip()
            movies.append(row)
except FileNotFoundError:
    print("❌ movies.csv file not found.")
    exit()


available_genres = []
for movie in movies:
    if movie["genre"].lower() not in [g.lower() for g in available_genres]:
        available_genres.append(movie["genre"])


print("       🎬 MOVIE RECOMMENDATION SYSTEM 🎬")
print("=" * 50)


while True:

  
    print("\nAvailable Genres:")
    for i, g in enumerate(available_genres, 1):
        print(f"  {i}. {g}")

   
    while True:
        try:
            choice_num = int(input("\nEnter Genre Number: "))
            if 1 <= choice_num <= len(available_genres):
                genre = available_genres[choice_num - 1].lower()
                break
            print(f"❌ Please enter a number between 1 and {len(available_genres)}.")
        except ValueError:
            print("❌ Invalid input. Please enter a number.")

   
    while True:
        try:
            min_rating = float(input("Enter Minimum Rating (1.0 - 5.0): "))
            if 1.0 <= min_rating <= 5.0:
                break
            print("❌ Rating must be between 1.0 and 5.0.")
        except ValueError:
            print("❌ Invalid input. Please enter a number like 3.5")

    print("\n🔍 Searching for movies...\n")

 
    matched_movies = []

    for movie in movies:
        if movie["genre"].lower() == genre and movie["rating"] >= min_rating:
            matched_movies.append(movie)

   
    matched_movies.sort(key=lambda m: m["rating"], reverse=True)

   
    if not matched_movies:
        print("❌ No matching movies found. Try a lower rating or different genre.")
    else:
        print(f"✅ Found {len(matched_movies)} movie(s) matching your preferences:\n")

        for movie in matched_movies:
            print("=" * 45)
            print(f"  🎥 Movie   : {movie['title']}")
            print(f"  ⭐ Rating  : {movie['rating']}")
            print(f"  🎭 Genre   : {movie['genre']}")
            print(f"  🎬 Watch Next:")
            print(f"     1. {movie['FirstMovieRecommendation']}")
            print(f"     2. {movie['SecondMovieRecommendation']}")
            print("=" * 45)


    choice = input("\nDo you want another recommendation? (yes/no): ").strip().lower()

    if choice != "yes":
        print("\n👋 Thank you for using Movie Recommendation System!")
        break