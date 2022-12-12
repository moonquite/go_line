import cv2
import numpy as np
import keyboard
from datetime import datetime as dt
from start import start
import os
now = dt.now()

funk = ['Select pictures', 'HSV', 'HSV_VIDEO']

img = ''













def start():
    os.system('cls')
    print('⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⢀⣤⣤⣶⣤⣤⣤⣤⣄⣀')
    print('⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⣠⣴⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣤⣄')
    print('⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⢀⣤⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠿⠿⠷⢄')
    print('⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⣠⣾⡿⢿⣿⡿⠿⠛⠛⠛⠉⡏⠉⠉⠉⠉⠛⠉')
    print('⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠁⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⡇')
    print('⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⢁')
    print('⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⢰⣄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⢸')
    print('⠄⠄⠄⠄⠄⠄⠄⠄⡀⠄⠄⠄⠄⠄⢸⣿⡄⠄⡀⠄⠄⠄⠄⠄⠄⠄⠄⢸⣀⠄')
    print('⠄⠄⠄⠄⠄⠄⠄⠄⢿⣆⣀⣤⣴⣶⣾⡿⣷⣤⣤⡀⠄⢀⣠⣤⣴⣶⣿⣿⣿⣸⠇')
    print('⠄⠄⠄⠄⠄⠄⠄⠄⢸⣿⠿⣿⣿⣻⣿⣬⣾⣿⣷⣶⣿⣿⣿⣿⣿⣿⣿⠟')
    print('⠄⠄⠄⠄⠄⠄⠥⣦⣾⣿⣵⠟⢛⣉⣥⡴⠾⠛⠛⠿⠿⣿⣿⣿⣿⠟⠁')
    print('⠄⠄⠄⠄⠄⢀⣩⣼⣿⣿⣷⠟⠛⠉⠄⣀⡀⠄⠄⠄⠄⠄⠙⢿⡁\t\t Hello!')
    print(f'⠄⠄⣠⣴⣾⣿⣿⣿⣿⡟⠁⠄⡤⠄⠈⢀⡤⠄⠄⠒⠂⠄⠄⠈⣿⡄\t\t\tTime {now:%d.%m.%Y %H:%M}')
    print('⠄⢿⣿⣿⣿⣿⣿⣿⡇⠄⠂⠄⠠⠄⠄⠈⠄⠄⠄⠄⠄⠄⠄⠄⢸⣷')
    print('⠄⠈⠉⠛⠛⠛⢿⣿⠄⠄⠐⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⢸⣿')
    print('⠄⠄⠄⠄⠄⠄⢸⣿⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⣼⣿')
    print('⠄⠄⠄⠄⠄⠄⠄⢿⡆⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⣰⣿⠃')
    print('⠄⠄⠄⠄⠄⠄⠄⠈⢿⣦⡀⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⣠⣾⣿⡃')
    print('⠄⠄⠄⠄⠄⠄⠄⠄⠄⠙⢿⣦⣤⣄⣀⣀⣀⣠⣤⣶⣿⣿⣿⣿⡿')
    print('⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠈⠙⢻⣿⣿⣿⣿⡿⠋⠁⠈⠉⠋⠁')
    print('⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⢿⣿⣿⡟')
    print('⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠈⠁')

    print('\n\n Choose from the list:')
    for i in funk: print(f'\t{i}')


    while 1:

        if keyboard.is_pressed('1'):
            select_pictures()
            break

        if keyboard.is_pressed('2'):
            hsv_line_video()
            

        if keyboard.is_pressed('3'):
            print('что')













def select_pictures():
    global img
    print('\n\nChoose a photo for work')
    for filename in os.listdir("Pictures"):
        print(filename)

    img = str(input('--->  '))

    start()










def hsv_line_video():
    global img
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
        print(img)
        img1 = cv2.imread(f'Pictures/{img}.png')
        
        h,w,_=img1.shape
        img1=cv2.resize(img1,(w,h))
        hsv = cv2.cvtColor(img1, cv2.COLOR_BGR2HSV )
    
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
        cv2.imshow('original', img1)
        #ch = cv2.waitKey(5)
        #if ch == 27:
        if keyboard.is_pressed('0'):
            break
    
    cv2.destroyAllWindows()
    
    start()







start()

