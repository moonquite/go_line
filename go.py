import cv2
import numpy as np
import time


img = 0 

def hsv_line_video():
    def nothing(*arg):
        pass

    cv2.namedWindow( "result" ) 
    cv2.namedWindow( "settings" )
    cv2.resizeWindow("settings", 500, 700)


    cv2.createTrackbar('h1', 'settings', 0, 180, nothing)
    cv2.createTrackbar('s1', 'settings', 0, 255, nothing)
    cv2.createTrackbar('v1', 'settings', 0, 255, nothing)
    cv2.createTrackbar('h2', 'settings', 180, 180, nothing)
    cv2.createTrackbar('s2', 'settings', 255, 255, nothing)
    cv2.createTrackbar('v2', 'settings', 255, 255, nothing)
    cv2.createTrackbar('er1', 'settings', 0, 30, nothing)
    cv2.createTrackbar('dil1', 'settings', 0, 30, nothing)
    cv2.createTrackbar('dil2', 'settings', 0, 30, nothing)
    cv2.createTrackbar('er2', 'settings', 0, 30, nothing)

    while True:
        img = cv2.imread('line.png')
        print(img)
        h,w,_=img.shape
        img=cv2.resize(img,(w,h))
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV )
    
        # считываем значения бегунков
        h1 = cv2.getTrackbarPos('h1', 'settings')
        s1 = cv2.getTrackbarPos('s1', 'settings')
        v1 = cv2.getTrackbarPos('v1', 'settings')
        h2 = cv2.getTrackbarPos('h2', 'settings')
        s2 = cv2.getTrackbarPos('s2', 'settings')
        v2 = cv2.getTrackbarPos('v2', 'settings')
        er1 = cv2.getTrackbarPos('er1', 'settings')
        dil1 = cv2.getTrackbarPos('dil1', 'settings')
        er2 = cv2.getTrackbarPos('er2', 'settings')
        dil2 = cv2.getTrackbarPos('dil2', 'settings')
        h_min = np.array((h1, s1, v1), np.uint8)
        h_max = np.array((h2, s2, v2), np.uint8)
        kernel = np.ones((5, 5), 'uint8')
        img_bin = cv2.inRange(hsv, h_min, h_max)
        img_bin = cv2.erode(img_bin, kernel, iterations=er1)
        img_bin = cv2.dilate(img_bin, kernel, iterations=dil1)
        img_bin = cv2.dilate(img_bin, kernel, iterations=dil2)
        img_bin = cv2.erode(img_bin, kernel, iterations=er2)
        cv2.imshow('result', img_bin)
        cv2.imshow('original', img)
        ch = cv2.waitKey(5)
        if ch == 27:
            break
    cv2.destroyAllWindows()



hsv_line_video()