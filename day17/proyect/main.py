import colorgram as c
directory = r'''day17\proyect\images\hirst_painting.jpg'''
colors = c.extract(directory, 6)
dict_colors = {}
list_color = []
for _ in range(6):
    dict_colors[_] =  colors[_].rgb



# rgb_1 = colors[0].rgb
# rgb_2 = colors[1].rgb
# rgb_3 = colors[2].rgb
# rgb_4 = colors[3].rgb
# rgb_5 = colors[4].rgb
# rgb_6 = colors[5].rgb
# print(rgb_1)
# print(rgb_2)