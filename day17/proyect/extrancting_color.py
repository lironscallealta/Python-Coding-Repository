import colorgram as c

directory = r"""day17\proyect\images\hirst_painting.jpg"""
colors = c.extract(directory, 15)
lenght_colors = len(colors)
dict_colors = {}
list_color_tuple = []

for _ in range(lenght_colors):
    dict_colors[_] = colors[_].rgb

for _ in range(lenght_colors):
    list_color_tuple.append(tuple(colors[_].rgb))

list_outcome = [
    (241, 249, 245),
    (238, 220, 114),
    (21, 111, 190),
    (217, 64, 98),
    (230, 151, 80),
    (208, 129, 167),
    (114, 148, 207), 
    (140, 90, 52),
    (37, 192, 121),
    (138, 182, 24),
    (109, 106, 191),
    (187, 19, 41),
]
