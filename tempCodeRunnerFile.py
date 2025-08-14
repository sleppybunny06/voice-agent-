import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from Backend.TextToSpeech import TextToSpeech
import time
import cv2
import pyautogui as p

start_time = time.time() 


def AuthenticateFace():

    flag = ""
    # Local Binary Patterns Histograms
    recognizer = cv2.face.LBPHFaceRecognizer_create()

    recognizer.read('Backend/facelock/trainer/trainer.yml')  # load trained model
    cascadePath = "Backend/facelock/haarcascade_frontalface_default.xml"
    # initializing haar cascade for object detection approach
    faceCascade = cv2.CascadeClassifier(cascadePath)

    font = cv2.FONT_HERSHEY_SIMPLEX  # denotes the font type

    name = 5 # number of persons you want to Recognize


    names = ['', 'Kshitij','Kshitij','Kshitij','Kshitij','Krishna']  # names, leave first empty bcz counter starts from 0


    cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)  # cv2.CAP_DSHOW to remove warning
    cam.set(3, 640)  # set video FrameWidht
    cam.set(4, 480)  # set video FrameHeight

    # Define min window size to be recognized as a face
    minW = 0.1*cam.get(3)
    minH = 0.1*cam.get(4)

    # flag = True

    while True:

        ret, img = cam.read()  # read the frames using the above created object

        # The function converts an input image from one color space to another
        converted_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        faces = faceCascade.detectMultiScale(
            converted_image,
            scaleFactor=1.2,
            minNeighbors=5,
            minSize=(int(minW), int(minH)),
        )

        for(x, y, w, h) in faces:

            # used to draw a rectangle on any image
            cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)

            # to predict on every single image
            id, accuracy = recognizer.predict(converted_image[y:y+h, x:x+w])
            print(f"Predicted ID: {id}, Accuracy: {accuracy}") 

            # Check if accuracy is less them 100 ==> "0" is perfect match

            if (accuracy < 80) and (id < len(names)):
                name = names[id]
                accuracy = "  {0}%".format(round(100 - accuracy))
                flag = 1

                TextToSpeech("Identity confirmed. Welcome back, Sir. Your dashboard is ready.")
                cam.release()
                cv2.destroyAllWindows()
                return flag
            
            else:
               name = "unknown"
               accuracy = "  {0}%".format(round(100 - accuracy))
               flag = 0

            # if (accuracy < 100):
            #     id = names[id]
            #     accuracy = "  {0}%".format(round(100 - accuracy))
            #     flag = 1
            # else:
            #     id = "unknown"
            #     accuracy = "  {0}%".format(round(100 - accuracy))
            #     flag = 0

            cv2.putText(img, str(name), (x+5, y-5), font, 1, (255, 255, 255), 2)
            cv2.putText(img, str(accuracy), (x+5, y+h-5),
                        font, 1, (255, 255, 0), 1)

        cv2.imshow('camera', img)

        k = cv2.waitKey(10) & 0xff  # Press 'ESC' for exiting video
        if k == 27:
            break
        if time.time() - start_time > 30:  # 30 seconds passed
            if flag == 0:
                TextToSpeech("Access denied. You are not authorized to use this system. This activity will be monitored. Sending message to sir, unusual login")
            break
            

    # Do a bit of cleanup
    
    cam.release()
    cv2.destroyAllWindows()
    return flag

if __name__ == "__main__":
    AuthenticateFace()
