import csv
def load_data():#to load data
    data = []
    with open("data.csv", "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["genre"] = row["genre"].split(",")
            data.append(row)
    return data
def recommend(movie_name, data):#to recommend movies
    target_genres = []    
    for item in data: #to find movie genres
        if item["title"].lower() == movie_name.lower():
            target_genres = item["genre"]
    if not target_genres:
        print("Movie not found!")
        return
    print("\nRecommended movies:")
    for item in data:
        if item["title"].lower() == movie_name.lower():
            continue
        for g in item["genre"]: # if any genre matches
            if g in target_genres:
                print("-", item["title"])
                break
# main
movies = load_data()
user_input = input("Enter a movie name: ")
recommend(user_input, movies)
