#!/usr/bin/python3


import rospy
import numpy as np
import tf

from geometry_msgs.msg import PoseStamped




if __name__ == '__main__':


    rospy.init_node('pose_transformer', anonymous = True)
    listener = tf.TransformListener()
    relative_pose_publisher = rospy.Publisher("world_to_cam_optical", PoseStamped, queue_size=1) 
    
    frequency_of_message = 30.0
    rate = rospy.Rate(frequency_of_message)
    
    while not rospy.is_shutdown():
        try:
            (trans,rot) = listener.lookupTransform('/bebop_camera_optical', '/world', rospy.Time(0))
            
            # Create PoseStamped message
            pose_msg = PoseStamped()
            pose_msg.header.stamp = rospy.Time.now()
            pose_msg.header.frame_id = "world_to_camera"
            
            pose_msg.pose.position.x = trans[0]
            pose_msg.pose.position.y = trans[1]
            pose_msg.pose.position.z = trans[2]
            pose_msg.pose.orientation.x = rot[0]
            pose_msg.pose.orientation.y = rot[1]
            pose_msg.pose.orientation.z = rot[2]
            pose_msg.pose.orientation.w = rot[3]
            
            # Publish the pose
            relative_pose_publisher.publish(pose_msg)
        except (tf.LookupException, tf.ConnectivityException, tf.ExtrapolationException):
            rospy.logwarn_once("Cannot transform from world to camera optical frame.")
            continue

         
          
        rate.sleep()
        
    
    
