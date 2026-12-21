travel_log = {
    "France": ["Paris", "Lille", "Dijon"],
    "Germany": ["Stuttgart", "Berlin"],
}

# Intenta descubrir cómo mostrar "Lille" from the nested List called travel_log.
lille = travel_log["France"][1]

print(lille)

# Recuerda cómo acceder a elementos anidados en una lista. Intenta mostrar "D" from the list nested_list.

nested_list = ["A", "B", ["C", "D"]]

D = nested_list[2][1]
print(D)
# Averigua cómo mostrar "Stuttgart" from the following list:

travel_log2 = {
    "France": {"cities_visited": ["Paris", "Lille", "Dijon"], "total_visits": 12},
    "Germany": {
        "cities_visited": ["Berlin", "Hamburg", "Stuttgart"],
        "total_visits": 5,
    },
}

stuttgart = travel_log2["Germany"]["cities_visited"][2]
print(stuttgart)

travel_log["France"][2] = "a" 

print(travel_log)


example : dict[str | int, int | list[int] | str] = {
    "a": 1,
    "b": 2,
    "c": 3,
}

example["c"] = [4,3,4,5]
example[8] = "great"

print(example)