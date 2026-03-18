#!/usr/bin/env python3

import rospy
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2

bridge = CvBridge()

def callback(msg):
    frame = bridge.imgmsg_to_cv2(msg, "bgr8")

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray,100,200)

    cv2.imshow("edges", edges)
    cv2.waitKey(1)

rospy.init_node("vision_node")
rospy.Subscriber("/image", Image, callback)
rospy.spin()
