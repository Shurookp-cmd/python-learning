movies = []

while True:
    movie = input("Enter you favorite movies : ")

    if movie == "stop":
        break
    movies.append(movie)

for item in movies:
    print(item)