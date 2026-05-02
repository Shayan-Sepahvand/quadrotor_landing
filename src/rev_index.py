import numpy as np
import json
# global li

# some_of_the_orb_points = np.load('./some.npy')
# with open('data.json', 'r') as json_file:
#     all_of_the_orb_points = json.load(json_file)
     
def reverse_index(some_of_the_orb_points, all_of_the_orb_points):
    
    nonzerointensity = np.nonzero(some_of_the_orb_points)
    li = zip(nonzerointensity[0], nonzerointensity[1])
    index_of_landing_points = []
    for  yc, xc in li:
        for key, value in all_of_the_orb_points.items():
            if (yc == value[0]) and (xc == value[1]):
                index_of_landing_points.append(key)
        
    return index_of_landing_points



# a = reverse_index(some_of_the_orb_points, all_of_the_orb_points)
# # print(a)

# print(all_of_the_orb_points['2417'])

# print(list(li))