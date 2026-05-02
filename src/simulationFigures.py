import numpy as np
import cv2
import matplotlib.pyplot as plt

#---------------------------------------------------------------------------------
plt.rcParams.update({'font.weight': 'bold', 'font.size': 10})
#---------------------------------------------------------------------------------


#---------------------------------------------------------------------------------
depthImg = np.load("./src/bebop_simulator/bebop_gazebo/src/depth_map.npy")
flattnessImg = np.load("./src/bebop_simulator/bebop_gazebo/src/flattness_map.npy")
inclinationImg = np.load("./src/bebop_simulator/bebop_gazebo/src/inclination_map.npy")
steepnessImg = np.load("./src/bebop_simulator/bebop_gazebo/src/steepness_map.npy")
fuzzyImg = np.load("./src/bebop_simulator/bebop_gazebo/src/fuzzy_map.npy")
#---------------------------------------------------------------------------------

#---------------------------------------------------------------------------------
maps, axes = plt.subplots(2, 2, figsize=(9, 6))

# Create the subplots
im1 = axes[0, 0].imshow(depthImg, cmap='CMRmap_r', interpolation='nearest')
axes[0, 0].set_title('a) Depth Variation')

im2 = axes[0, 1].imshow(flattnessImg, cmap='CMRmap_r', interpolation='nearest')
axes[0, 1].set_title('b) Flattness Map')

im3 = axes[1, 0].imshow(inclinationImg, cmap='CMRmap_r', interpolation='nearest')
axes[1, 0].set_title('c) Inclination Map')

im4 = axes[1, 1].imshow(steepnessImg, cmap='CMRmap_r', interpolation='nearest')
axes[1, 1].set_title('d) Steepness Map')



# Add a single color bar for all subplots
cbar = maps.colorbar(im1, ax=axes.ravel().tolist(), shrink=1,  orientation='vertical', fraction = 1, anchor = (1.05,0))

plt.subplots_adjust(hspace=0.2)
plt.savefig('maps.eps', format='eps')
plt.show()
#---------------------------------------------------------------------------------


maps1, axes1 = plt.subplots(2, 2, figsize=(9, 6))

im5 = axes1[0, 0].imshow(fuzzyImg, cmap='CMRmap_r', interpolation='nearest')
axes1[0, 0].set_title('a) Fuzzy Map')


# plt.subplots_adjust(hspace=0.2)
# plt.savefig('maps.eps', format='eps')
plt.show()