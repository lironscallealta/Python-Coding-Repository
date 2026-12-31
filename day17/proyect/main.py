import colorgram as c

directory = r"""day17\proyect\images\hirst_painting.jpg"""
colors = c.extract(directory, 6)
lenght_colors = len(colors)
dict_colors = {}
list_color_tuple = []
list_color_colorgram_class = []
for _ in range(lenght_colors):
    dict_colors[_] = colors[_].rgb

for _ in range(lenght_colors):
    list_color_tuple.append(tuple(colors[_].rgb))

for _ in range(lenght_colors):
    list_color_colorgram_class.append(colors[_].rgb)





