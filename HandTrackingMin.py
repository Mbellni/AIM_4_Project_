"""
This script was created following a YouTube tutorial on hand detection and finger control. 
I plan to use finger control section in the video as the input mechanism for an Etch A Sketch-style program.

Disclaimer: All the code below is based on the tutorial linked below and does not belong to me.
Tutorial link: https://www.youtube.com/watch?v=01sAkU_NvOY&t=12551s

LLM Disclaimer: All changes made to this code were done with the help of ChatGPT.
There were some bits that ChaGPT reccommended and that I'll include in my final code,
as they can be quite useful.
"""



import cv2
import mediapipe as mp
import time

cap = cv2.VideoCapture(0) # this changed from a 1 to a 0

mpHands = mp.solutions.hands
hands = mpHands.Hands()
mpDraw = mp.solutions.drawing_utils

pTime = 0
#the cTime here disappeared

while True:
    success, img = cap.read()
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)

    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            for id, lm in enumerate(handLms.landmark):
                h, w, c = img.shape
                cx, cy = int(lm.x * w), int(lm.y * h)
                cv2.circle(img, (cx, cy), 15, (255, 0, 255), cv2.FILLED)
                #all prints here were removed

            mpDraw.draw_landmarks(img, handLms, mpHands.HAND_CONNECTIONS)

    cTime = time.time()
    fps = 1 / (cTime - pTime)
    pTime = cTime

    cv2.putText(img, str(int(fps)), (10, 70), cv2.FONT_HERSHEY_PLAIN, 3,
                (255, 0, 255), 3)

    cv2.imshow("Image", img)
    #ChaGPT added this "quit" button that is extremely useful in terminating the script
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# these 2 lines of code were not included in the original tutorial and I think they were some of the changes made recently.
cap.release()
cv2.destroyAllWindows()