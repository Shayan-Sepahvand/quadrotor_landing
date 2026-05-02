#!/usr/bin/python3

# =================================================================================================
import rospy
import numpy as np
import ros_numpy
import cv2
import open3d as o3d
from scipy.spatial import KDTree
import UPAFuzzySystems as UPAfs
from fuzz import Mamdani1
from rev_index import reverse_index
from bestORBFinder import bestfind
import time

from lib_cloud_conversion_between_Open3D_and_ROS import convertCloudFromRosToOpen3d

from geometry_msgs.msg import Twist
from geometry_msgs.msg import PoseStamped
from geometry_msgs.msg import Point

from sensor_msgs.msg import Image, CompressedImage, PointCloud2 #the data class object
from cv_bridge import CvBridge # the image rostopic needs to be converted to the opencv image 
# =================================================================================================

# global start_landing_flag
# start_landing_flag = False

def init():
    '''
    ROS nodes
    '''
    global loop_counter, landing_permission
    loop_counter = 0
    landing_permission = False
    # =================================================== 
    rospy.init_node('stereo_image')
    # name: This is the name of the topic to which the subscriber subscribes. It is a string representing the ROS topic's name (use rostopic list)
    # data_class: This is the class of the message type that the subscriber will receive (use rostopic info) (Image and also it should be imported from)
    image_subscriber = rospy.Subscriber(name = "/realsense/color/image_raw", data_class = Image, callback = ColorImgDisplay, queue_size = 10)
    # image_subscriber = rospy.Subscriber(name = "/realsense/color/image_raw/compressed", data_class = CompressedImage, callback = ImageCallback, queue_size = 10)
    # image_subscriber_left  = message_filters.Subscriber("/realsense/infra1/image_raw", Image)
    # image_subscriber_right = message_filters.Subscriber("/realsense/infra2/image_raw", Image)
    
    depthimg_subscriber = rospy.Subscriber("/realsense/depth/image_raw", Image, depthCallBack)
    orbslam_point_cloud_subscriber = rospy.Subscriber("/orb_slam3/tracked_points", PointCloud2, ORBSLAMCloudPoints)
    point_cloud_subscriber = rospy.Subscriber("/realsense/depth/color/points", PointCloud2, pointCloudCallback)
    orb_pose_subscriber = rospy.Subscriber("/orb_slam3/camera_pose", PoseStamped, ORBImg)
    # ts = message_filters.TimeSynchronizer(fs = [image_subscriber_left, image_subscriber_right],
    #                                       queue_size = 20, reset = True)
    # ts.registerCallback(callBack)
    #==================== Publisher
    
    # # make it global since we need to call it the image callback function (at some point)
    # twist_publisher = rospy.Publisher(name = "/cmd_vel", data_class = Twist, queue_size = 1)
    global best_world_point_publisher
    best_world_point_publisher = rospy.Publisher("best_world_points", Point, latch = True, queue_size=1)
    # ===================================================    
    rospy.spin()

#===================================================================================================uncomment to show the color image
def ColorImgDisplay(msg):
    '''
    callback to display the color image of the camera
    '''
    opencvObj = CvBridge()
    color_img = opencvObj.imgmsg_to_cv2(msg, desired_encoding = '8UC3')
    np.save('./color_img', color_img)
    cv2.imshow("RGB Image", color_img)
    cv2.waitKey(0)   
    return 0 
 #===================================================================================================
 
 
def depthCallBack(msg):
    '''
    The depth image is a single-channel float32 image
    in the depth image the values is the distance in mm in z axis
    CV_<bit-depth>{U|S|F}C(<number_of_channels>)
    
    this callback obtains the depth varianc and the flatness images
    '''
    global image_norm
    #=================================================================================================== Convert from rostopic to opencv object
    opencvObj = CvBridge()
    image_depth = opencvObj.imgmsg_to_cv2(msg, desired_encoding = '32FC1')
    global imsize, depth_var_map, flattness_image, image_norm
    imsize = image_depth.shape
    #=================================================================================================== Depth variance image
    image_norm = cv2.normalize(image_depth, None, 0, 1, cv2.NORM_MINMAX, dtype = cv2.CV_32FC1)
    var_image = image_variance_filter(image_norm, (3,3))
    var_image_norm = cv2.normalize(var_image, None, 0, 1, cv2.NORM_MINMAX, dtype = cv2.CV_32FC1)
    depth_var_map = np.exp(-var_image_norm)
    depth_var_map = cv2.normalize(depth_var_map, None, 0, 1, cv2.NORM_MINMAX, dtype = cv2.CV_32FC1)
    #=================================================================================================== Flattness image
    image_depth_uint = cv2.normalize(image_depth, None, 0, 255, cv2.NORM_MINMAX, dtype = cv2.CV_8UC1)
    # image_edge = cv2.Canny(image = image_depth_uint, threshold1 = 50, threshold2 = 220, apertureSize = 3, L2gradient = True
    [_,image_depth_uint_bin] = cv2.threshold(src=image_depth_uint,  thresh = 220, maxval = 255, type = cv2.THRESH_BINARY)
    # [_,image_depth_uint_bin] = cv2.threshold( image_depth_uint, 150, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    # image_edge = cv2.bitwise_not(image_depth_uint_bin)
    flattness_image	= cv2.distanceTransform(src = image_depth_uint_bin, distanceType = cv2.DIST_L2, maskSize = 5)
    flattness_image = cv2.normalize(flattness_image, None, 0, 1, cv2.NORM_MINMAX, dtype = cv2.CV_32FC1)
    #=================================================================================================== code to show and store the image
    # print("Depth variance map: Done \n")
    np.save('./depth_fifth_fuzzy', depth_var_map)
    np.save('./flattness_fifth_fuzzy', flattness_image)
    # cv2.imshow("Depth Images", flattness_image)
    # cv2.waitKey(0)   
    #===================================================================================================
    return 0




def image_variance_filter(image, neighborhood_size):
    '''
    
    '''
    mu1 = cv2.blur(src = image, ksize=neighborhood_size)
    meanimgaesquare = image * image
    mu2 = cv2.blur(src = meanimgaesquare, ksize=neighborhood_size)
    local_variance = np.sqrt(np.abs(mu2 - mu1 ** 2)) 
    return local_variance



def pointCloudCallback(msg):
    
    global imsize, steepness_norm, inclination_norm, flattness_image, depth_var_map, fuzzy_landing_map
    

    # =======================================================================================steepness image
    pc = ros_numpy.point_cloud2.pointcloud2_to_xyz_array(msg, True)  
    # pcarray = ros_numpy.point_cloud2.pointcloud2_to_array(msg)  
    
    pclinOpen3d = convertCloudFromRosToOpen3d(msg)
    # pclinOpen3d.Image
    # pclinOpen3d = pclinOpen3d.voxel_down_sample(voxel_size=0.05)
    pclinOpen3d.estimate_normals(search_param=o3d.geometry.KDTreeSearchParamHybrid(radius=0.1, max_nn=30))
    
    # o3d.visualization.draw_geometries([pclinOpen3d],
    #                             zoom = 0.3412,
    #                             front = [0.4257, -0.2125, -0.8795],
    #                             lookat = [2.6172, 2.0475, 1.532],
    #                             up = [-0.0694, -0.9768, 0.2024],
    #                             point_show_normal=False)
    
    xyzpoints = np.asarray(pclinOpen3d.points)
    normals_array = np.asarray(pclinOpen3d.normals)
    # print(normals_array.shape)
    P = np.array([695.9951171875, 0.0, 640.0, 0.0, 0.0, 695.9951171875, 360.0, 0.0, 0.0, 0.0, 1.0, 0.0])
    P = np.reshape(a = P, newshape = (3,4))
    steepness = np.zeros(shape=imsize)
    # print(imsize)
    k = 0
    for normal in normals_array:

        theta = np.arccos(normal[2])
        # we need to reproject the clould points to the left camera image plane so that we can have the steepness image
        mappoint = xyzpoints[k, :]
        mappoint = np.append(mappoint, 1)
        imagepoint = P @ mappoint
        u = imagepoint[0]/imagepoint[2]
        u = np.int64(u)
        v = imagepoint[1]/imagepoint[2]
        v = np.int64(v)
        steepness[v, u] = np.exp(-theta**2)
        k += 1
    
    steepness_norm = cv2.normalize(src=steepness, dst=None, alpha=0, beta=255, norm_type=cv2.NORM_MINMAX, dtype=cv2.CV_8UC1)
    steepness_norm = cv2.bitwise_not(steepness_norm)
    #=================================================================================================== code to show and store the image
    # print("steepness: Done!\n")
    np.save('./steepness_fifth_fuzzy', steepness_norm)
    # cv2.imshow("Steepness Image", steepness_norm)
    # cv2.waitKey(0) 
    #======================================================================================inclination image
    eigens = compute_curvature(pclinOpen3d, 0.1)
    inclination = np.zeros(shape=imsize)
    k = 0
   
    for eigen in eigens:
        # we need to reproject the clould points to the left camera image plane so that we can have the steepness image
        mappoint = xyzpoints[k, :]
        mappoint = np.append(mappoint, 1)
        imagepoint = P @ mappoint
        u = imagepoint[0]/imagepoint[2]
        u = np.int64(u)
        v = imagepoint[1]/imagepoint[2]
        v = np.int64(v)
        eigen = np.array(eigen)
        try:
            pcz = eigen[2]/np.sum(eigen)
            tmp = np.sqrt(np.abs(np.max(eigen)))/np.sqrt(pcz)
            inclination[v, u] = np.exp(-tmp)
        except: 
            inclination[v, u] = 0
        # print(k)
        k += 1
    
    inclination_norm = cv2.normalize(src=inclination, dst=None, alpha=0, beta=255, norm_type=cv2.NORM_MINMAX, dtype=cv2.CV_8UC1)
    inclination_norm = cv2.bitwise_not(inclination_norm)   

    #=================================================================================================== code to show and store the image
    # downpcd = pclinOpen3d.voxel_down_sample(voxel_size=0.05)
    # o3d.visualization.draw_geometries([downpcd])
    # print("inclination: Done!\n")
    np.save('./inclination_fifth_fuzzy', inclination_norm)
    # cv2.imshow("Inclination Image", inclination_norm)
    # cv2.waitKey(0) 
    #===================================================================================================
    
    point_to_land = landing_score(Mamdani1, depth_var_map, steepness_norm, inclination_norm, flattness_image)

    return 0




def compute_curvature(pcd, radius):

    points = np.asarray(pcd.points)
    tree = KDTree(points)
    curvature = [0] * points.shape[0]

    for index, point in enumerate(points):
        indices = tree.query_ball_point(point, radius)

        # local covariance
        M = np.array([ points[i] for i in indices ]).T
        M = np.cov(M)

        # eigen decomposition
        try:
            V, E = np.linalg.eig(M)
        except:
            continue
        # h3 < h2 < h1
        h1, h2, h3 = V

        curvature[index] = V
    return curvature


# def compute_curvature2(pclinOpen3d, radius):
#     curvature = o3d.geometry.compute_point_cloud_mean_and_covariance(pclinOpen3d)
#     return curvature


def landing_score(Mamdani1, depth_var_map, steepness_norm, inclination_norm, flattness_image):
    
    global landing_permission, four_world_points_in_slam_coordinate
   
    print("---------------------- \nCreating the fuzzy landing score image...\n")
    
    steepness_norm = cv2.normalize(steepness_norm, None, 0, 1, cv2.NORM_MINMAX, dtype = cv2.CV_32FC1)
    inclination_norm = cv2.normalize(inclination_norm, None, 0, 1, cv2.NORM_MINMAX, dtype = cv2.CV_32FC1)
    
    goal_shape = (320, 180)
    depth_var_map_rsz = cv2.resize(src=depth_var_map, dsize=goal_shape, dst=None, interpolation=cv2.INTER_NEAREST)
    steepness_norm_rsz = cv2.resize(src=steepness_norm, dsize=goal_shape, dst=None, interpolation=cv2.INTER_NEAREST)
    inclination_norm_rsz = cv2.resize(src=inclination_norm, dsize=goal_shape, dst=None, interpolation=cv2.INTER_NEAREST)
    flattness_image_rsz = cv2.resize(src=flattness_image, dsize=goal_shape, dst=None, interpolation=cv2.INTER_NEAREST)
    
    resize_img_shape = np.shape(depth_var_map_rsz)
    # print(resize_img_shape)
    # print(steepness_norm.shape)
    lading_score_img = np.ones(shape=resize_img_shape)
    tic = time.time()
    k = 0
    # define the fuzzy input sets and their membership function (for pixel-wise operation)
    # redfine the input fuzzy sets to be between 0 and 1 (also output should be also between 0 and 1)
    for i in range(resize_img_shape[0]):
        for j in range(resize_img_shape[1]):
            k = k + 1
            input = np.array([[depth_var_map_rsz[i,j], steepness_norm_rsz[i,j],
                            inclination_norm_rsz[i,j], flattness_image_rsz[i,j]]])
            
            print(f"Progress: {k/(resize_img_shape[0]*resize_img_shape[1])}")
            lading_score_img[i,j] = Mamdani1.fuzzy_system_sim(input)
            # lading_score_img[i,j] = np.exp(-depth_var_map_rsz[i,j]) * np.exp(-steepness_norm_rsz[i,j]) * np.exp(-inclination_norm_rsz[i,j]) * np.exp(-flattness_image_rsz[i,j])
             
            # print(lading_score_img[i,j])
    
    toc = time.time()
    elapsedtime = toc - tic
    
    ## uncomment the next line for the bays (********important**********)
    # lading_score_img = np.abs(1-lading_score_img) 
    # fuzzy_landing_map = cv2.normalize(lading_score_img, None, 0, 1, cv2.NORM_MINMAX, dtype = cv2.CV_32FC1)
    fuzzy_landing_map = cv2.normalize(lading_score_img, None, 0, 255, cv2.NORM_MINMAX, dtype = cv2.CV_8UC1)

    #=================================================================================================== code to show and store the image
    np.save('./landing_fifth_fuzzy.npy', fuzzy_landing_map)
    cv2.imshow("Landing Score Image", fuzzy_landing_map)
    cv2.waitKey(0)
    # print("The fuzzy landing score: Done.\n")
    # print(f" The time took for the algorithm to complete: {elapsedtime} seconds\n.")
    #=================================================================================================== resize the fuzzy map and convert it to a mask
    size = (9, 9)
    shape = cv2.MORPH_ELLIPSE
    kernel = cv2.getStructuringElement(shape, size)
    min_image = cv2.erode(fuzzy_landing_map, kernel)
    # Uncomment the next line for fuzzy map (*** important ***)
    ret2,th2 = cv2.threshold(fuzzy_landing_map,0.7,1,cv2.THRESH_BINARY)
    ret2,th2 = cv2.threshold(min_image,0.6,1,cv2.THRESH_BINARY)
    cv2.normalize(min_image, None, 0, 1, cv2.NORM_MINMAX, dtype = cv2.CV_32FC1)
    ret2, binary_img = cv2.threshold(min_image, 0.5,1, cv2.THRESH_BINARY)
    resizedimg = cv2.resize(src = binary_img, dsize = (imsize[1], imsize[0]))
    
    
    
    ORBimg_u = cv2.normalize(ORBimg, None, 0, 1, cv2.NORM_MINMAX, dtype = cv2.CV_32FC1)
    # cv2.imshow("Binary Image", ORBimg_u)
    # cv2.waitKey(0)
    # cv2.imshow("resized binary image", resizedimg)
    # cv2.waitKey(0)
    
    maskedImg  = cv2.bitwise_and(ORBimg_u, resizedimg, None)
    #=================================================================================================== code to show and store the image
    # np.save('./min_img_third', min_image)
    # np.save('./masked_img_fourth_bays', maskedImg)
    # cv2.imshow("Min Image", min_image)
    # cv2.imshow("Masked Image", maskedImg)
    # cv2.waitKey(0)
    #===================================================================================================
    ##### -----> best point[ 0.81110238 -0.82861305  0.98405479]  
    


    index_of_landing_points = reverse_index(maskedImg, dict_of_coordinates)
    
    # recover the world points
    list_of_world_points = []
    for tt in index_of_landing_points:
        w = dict_of_world_points[tt]
        list_of_world_points.append(w)
    
    # convert the list of tuples to a (N by 3) numpy array. 
    
    usful_world_points = np.zeros(shape=(len(list_of_world_points),3))
    ccc = 0
    for wpoint in list_of_world_points:
        usful_world_points[ccc,:] = wpoint
        ccc = ccc + 1
        
    
    ORB_O3D = o3d.geometry.PointCloud()
    ORB_O3D.points = o3d.utility.Vector3dVector(usful_world_points)
    # o3d.io.write_point_cloud('ORBCLP.pcd', ORB_O3D)

    # o3d.visualization.draw_geometries([ORB_O3D])
    # ORB_O3D.estimate_normals(search_param=o3d.geometry.KDTreeSearchParamHybrid(radius=0.1, max_nn=30))
    # best_normals_array = np.asarray(ORB_O3D.normals)
    # theta_b = []
    # for normal_b in best_normals_array:
    #     try:
    #         theta = np.arccos(normal_b[2])
    #         theta_b.append(theta)
    #         #write a condition to check the validity of the normal vector
    #     except:
    #         continue
        
    # theta_b = np.array([theta_b])
    # best_index=np.argmin(theta_b)
    # print(best_index)
    
    # Perform DBSCAN clustering
   
    # # Get the number of clusters
    # print(labels)
    # flattest_cluster_id = find_flattest_cluster(ORB_O3D, labels)
    # # Extract the flattest cluster
    # flattest_cluster_indices = np.where(labels == flattest_cluster_id)[0]
    # flattest_cluster_points = np.asarray(ORB_O3D.points)[flattest_cluster_indices]
    # # choose a random point to land and perform the ibvs using SLAM camera pose estimation and the world point coordinates
    # print(flattest_cluster_points)
    # random_index = np.random.choice(usful_world_points.shape[0])
    
    # # Get the random row
    point_to_land, po = bestfind(ORB_O3D)
    
    
    bestorbpoints = np.zeros(shape=(imsize[0],imsize[1]))
    K = np.array([462.1379699707031, 0.0, 640, 0.0, 462.1379699707031, 360, 0.0, 0.0, 1.0])
    K = K.reshape((3,3))
    #
    altitude = 0.05
    RT = np.array([[1, 0, 0, 0],
                   [0, 1, 0, 0],
                   [0, 0, 1, altitude]])

    for point in po:
        WP = np.append(point, 1)
        p = K @ RT @ WP
        xc = p[0]/p[2]
        yc = p[1]/p[2]
    
        if (xc>0 and yc>0):
            try:
                # print(dict_of_coordinates)
                bestorbpoints[int(yc), int(xc)] = 1
            
            except:
                pass 
        
   
    # cv2.imshow('Two Images', bestorbpoints)
    # cv2.waitKey(0) 
    
    # np.save('./bestimg_fourth_bays', bestorbpoints)
    # generate four synthesis points with a z-axis offset (two times the uav size should be the area of the square) 
    # publish these four world points to the ibvs controller node and also in that ibvs node subscribe to the camera pose published by ORBSLAM.
    # four_world_points_in_slam_coordinate = np.zeros(shape=(4,3))
    print(point_to_land)
    # print(four_world_points_in_slam_coordinate)
    # if (np.any(four_world_points_in_slam_coordinate)):
    #     landing_permission = True
    
    
    
    global best_world_point_publisher
    # check if the landing is permitted, otherwise pulish a zero matrix
    data_to_send = Point()

    print("Best world points are being published...\n")
    # Check if landing is permitted
    data_to_send.x = point_to_land[0]
    data_to_send.y = point_to_land[1]
    data_to_send.z = point_to_land[2]

    # Publish the message
    best_world_point_publisher.publish(data_to_send)
    
    
    return point_to_land



def ORBSLAMCloudPoints(msg):
    global ORBPoints
    ORBPoints = convertCloudFromRosToOpen3d(msg)
    # o3d.visualization.draw_geometries([ORBPoints])
    return 0


def ORBImg(msg):
    
    time.sleep(5)
    global ORBimg, dict_of_coordinates, dict_of_world_points
    # The poistition of the markers in the camera frame
    ORB_world_points = np.asarray(ORBPoints.points)
    
    
    # (451, 329)
    # px = 1280/2
    # py = 720/2
    # fx = 462.1379699707031
    # fy = 462.1379699707031
    
    K = np.array([462.1379699707031, 0.0, 640, 0.0, 462.1379699707031, 360, 0.0, 0.0, 1.0])
    K = K.reshape((3,3))
    
    ## camera exterinsic matrix
    altitude = 0.05
    RT = np.array([[1, 0, 0, 0],
                   [0, 1, 0, 0],
                   [0, 0, 1, altitude]])
    ##
    
    dict_of_coordinates = {}
    dict_of_world_points = {}
    ORBimg = np.zeros(shape=(imsize[0],imsize[1]))
    
    point_index = 0
    # a for loop to calculate the poistion of the orb points in the image
    for point in ORB_world_points:
        
        point_index = point_index + 1  
        xi = point[0]
        yi = point[1]
        zi = point[2]
        WP = np.append(point, 1)
        p = K @ RT @ WP
        xc = p[0]/p[2]
        yc = p[1]/p[2]
        dict_of_world_points[point_index] = (xi, yi, zi)
        if (xc>0 and yc>0):
            try:
                dict_of_coordinates[point_index] = (int(yc), int(xc))
                # print(dict_of_coordinates)
                ORBimg[int(yc), int(xc)] = 1
            except:
                pass 
              
    # # Save dictionary to a JSON file
    # with open('data.json', 'w') as json_file:
    #     json.dump(dict_of_coordinates, json_file)

    # np.save('./allofkeypoints_fourth_bays',ORBimg)
    cv2.imshow("Landing Score Image", ORBimg)
    cv2.waitKey(0)
    
 
    # [462.1379699707031, 0.0, 320.0, 0.0, 0.0, 462.1379699707031, 240.0, 0.0, 0.0, 0.0, 1.0, 0.0]
    return 0


def find_flattest_cluster(pcd, labels):
    # Create a dictionary to store the z-variances of each cluster
    cluster_variances = {}
    max_label = labels.max()
    # Iterate over each cluster
    for cluster_id in range(max_label + 1):
        # Get the indices of the points in the current cluster
        cluster_indices = np.where(labels == cluster_id)[0]
        
        # Extract the z-coordinates of the points in the current cluster
        z_coords = np.asarray(pcd.points)[cluster_indices, 2]
        
        # Compute the variance of the z-coordinates
        variance = np.var(z_coords)
        
        # Store the variance in the dictionary
        cluster_variances[cluster_id] = variance
    
    # Find the cluster with the minimum variance
    flattest_cluster_id = min(cluster_variances, key=cluster_variances.get)
    return flattest_cluster_id

    
  
    
    
    
# ===================================================
if __name__ == '__main__':
    init()