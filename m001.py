import motors
import time
from datetime import datetime as dt
from picamera.array import PiRGBArray
from picamera import PiCamera
import cv2
import numpy as np
import traceback
import math
import solve


left=0
right=1

debug = 0

motor = motors.Motors()

cap = cv2.VideoCapture(0)
_,img = cap.read()

time.sleep(1)

def map(x,in_min,in_max,out_min,out_max):
  return (x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min;
  
  
def action(vel, steering):
    if vel>1: vel=1
    if vel<0: vel=0
    if steering>1: steering=1
    if steering<-1: steering=-1
    sp = map(vel,0,1,0,255)
    correct = steering * sp
    spL = int(sp+correct)
    spR = int(sp-correct)
    if spL>255: spL=255 
    if spR>255: spR=255
    if spL<0: spL=0
    if spR<0: spR=0
    motor.set_direction(left,1)
    motor.set_speed(left,spL)
    motor.set_direction(right,1)
    motor.set_speed(right,spR)


stepcounter=0
average_pose = []

y_lane = False
lane = 1
while True:
  try:
    start = dt.now()
    stepcounter+=1
    if stepcounter>1000: break
    _,img = cap.read()
    #cv2.imwrite(f"images/{time.time()}.jpg",img)
    
    s_y = (35,100,101)
    f_y = (50,254,227)
 
    vel = 0.35
    
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    
    img_bin_y = cv2.inRange(hsv, s_y, f_y)
    
    #detect_duck = np.sum(cv2.inRange(hsv, s_rduck, f_rduck))>2000000
    
    y_sensor =[0 for i in range(7)]
    for i,x in enumerate(range(5,630,90)):
      y_sensor[i] = np.sum(img_bin_y[360:410,x:x+90])
    y_error = (np.argmax(y_sensor)-lane)
    steering = y_error/2
    if sum(y_sensor)>0:
      y_lane = True
    else: y_lane = False
    if detect_duck:
      action(0.3,-0.3)
      time.sleep(3)
      action(0.3,0.3)
      time.sleep(1)
    else: action(0.35,steering)
      
 

    
    
  except Exception as e:
    action (0,0)
    print("error",e)
    break

action (0,0)  
