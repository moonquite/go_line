import numpy as np
import cv2 


def aa():
    a = (0,24,222)
    b = (180,255,255)
    
    img = cv2.imread('12.png')

    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)


    img_bin = cv2.inRange(hsv, a, b)
    cv2.imshow('orig',img)

    cv2.imshow('img_bin',img_bin)
    edges = cv2.Canny(img_bin,100,200)
    cv2.imshow('123',edges)

def video():
    a = (0,24,222)
    b = (180,255,255)
    cv2.namedWindow("preview")
    vc = cv2.VideoCapture(1)


    while 1:
        rval, frame = vc.read()
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        img_bin = cv2.inRange(hsv, a, b)
        edges = cv2.Canny(img_bin,100,200)
        print(img_bin)
        cv2.imshow("preview", img_bin)
        cv2.imshow('edges', edges)

        img_bin = cv2.inRange(hsv, a, b)
        
        key = cv2.waitKey(20)
        if key == 27: # exit on ESC
            break
video()
