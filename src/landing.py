
import open3d as o3d
import numpy as np
import cv2

# ___________________________________________________________________________________

class landing():

    def __init__(self, input_img, fuzzyImg):
        '''
        class constructor
        needs change we should replace input_img with cloud points
        '''
        input_img = cv2.cvtColor(input_img, cv2.COLOR_BGR2GRAY)
        fuzzyImg = cv2.cvtColor(fuzzyImg, cv2.COLOR_BGR2GRAY)
        self.img = input_img
        self.fimg = fuzzyImg
        pass
        
    def bestfind(self, pcd):
        """
        Docstring for bestfind
        # Load your point cloud
        :param pcd: Description
        """

        pcd.estimate_normals(search_param=o3d.geometry.KDTreeSearchParamKNN(knn=30))
        distances = pcd.compute_nearest_neighbor_distance()
        avg_distance = np.mean(distances)
        labels = np.array(pcd.cluster_dbscan(eps=avg_distance*2, min_points=3, print_progress=False))
        largest_cluster_label = np.bincount(labels[labels >= 0]).argmax()
        largest_cluster = pcd.select_by_index(np.where(labels == 9)[0])
        po = np.asarray(largest_cluster.points)
        center_to_land = np.mean(po, axis=0)
        return center_to_land, po
       
    def bestpixelfinder(self):
        '''
        Takes the class object and returns the binary landing map
        '''
        img = self.fimg
        size = (9, 9)
        shape = cv2.MORPH_ELLIPSE
        kernel = cv2.getStructuringElement(shape, size)
        min_image = cv2.erode(img, kernel)
        ret2,th2 = cv2.threshold(min_image,200,255,cv2.THRESH_BINARY)
        return th2  

    
    def maskedimg(self):
        '''
        returns the masked image which shows where appropriate for landing
        '''
        fimgSize = self.fimg.shape
        print(fimgSize)        
        resizedimg = cv2.resize(src = self.img, dsize = (fimgSize[1], fimgSize[0]))
        binImg = self.bestpixelfinder()
        print(resizedimg.shape)
        self.maskedImg  = cv2.bitwise_and(resizedimg, binImg, None)
        return self


    def reverse_index(some_of_the_orb_points, all_of_the_orb_points):
        
        nonzerointensity = np.nonzero(some_of_the_orb_points)
        li = zip(nonzerointensity[0], nonzerointensity[1])
        index_of_landing_points = []
        for  yc, xc in li:
            for key, value in all_of_the_orb_points.items():
                if (yc == value[0]) and (xc == value[1]):
                    index_of_landing_points.append(key)
            
        return index_of_landing_points
# ___________________________________________________________________________________
