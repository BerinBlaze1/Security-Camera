############################################################################################################
# IMPORTS
############################################################################################################


import cv2
import time
from emailing import send_email
import glob
import os
from threading import Thread


############################################################################################################
# SETUP VIDEO
############################################################################################################


video = cv2.VideoCapture(0)
time.sleep(1)

first_frame = None
status_list = []
count = 0


############################################################################################################
# FUNCTIONS
############################################################################################################


def clean_folder():
    # Import the image using the glob library
    images = glob.glob("images/*.png")
    # Refresh from previous image
    for image in images:
        os.remove(image)


############################################################################################################
# MAIN
############################################################################################################


while True:
    status = 0
    check, frame = video.read()
    # Grey out image
    grey_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    # Add blur for distiction between white and dark regions
    grey_frame_blur = cv2.GaussianBlur(grey_frame, (21, 21), 0)

    if first_frame is None:
        first_frame = grey_frame_blur

    delta_frame = cv2.absdiff(first_frame, grey_frame_blur)

    thresh_frame = cv2.threshold(delta_frame,
    65, 255, cv2.THRESH_BINARY)[1]
    dil_frame = cv2.dilate(thresh_frame, None, iterations=2)

    contours, check = cv2.findContours(dil_frame,
    cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for contour in contours:
        # Raise contour value to raise the sensitivity of the motion detector
        # Check if the motion is under acceptable limit
        if cv2.contourArea(contour) < 35000:
            continue

        # Define the rectangle drawing on the
        x, y, w, h = cv2.boundingRect(contour)
        rectangle = cv2.rectangle(frame, (x,y), (x+w, y+h), (0,255,0), 3)
        # Sketch the rectangle around moving object in the camera view
        if rectangle.any():
            status = 1
            cv2.imwrite(f"images/img_{count}.png", frame)
            count = count + 1
            all_images = glob.glob("images/*.png")
            mid_image = int(len(all_images) / 2)
            object_image = all_images[mid_image]


    status_list.append(status)
    status_list = status_list[-2:]

    if status_list[0] == 1 and status_list[1] == 0:
        email_thread = Thread(target=send_email, args=(object_image, ))
        email_thread.daemon = True
        clean_thread = Thread(target=clean_folder)
        clean_thread.daemon = True

        email_thread.start()

    # Show video live
    cv2.imshow("my_video", frame)

    key = cv2.waitKey(1)
    if key == ord('q'):
        break

video.release()
clean_thread.start()

