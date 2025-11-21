import cv2
import numpy as np
import face_recognition
import os


Path =  'Gesichtserkennung_neu\Gesichter'
images = []
classNames = []
myList = os.listdir(Path)
print(myList)
for cls in myList:
    currentImage = cv2.imread(f'{Path}/{cls}')
    images.append(currentImage)
    classNames.append(os.path.splitext(cls)[0])
print(classNames)

def findEncodings(images):
    encodeList = []
    for img in images:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        encode = face_recognition.face_encodings(img)[0]
        encodeList.append(encode)
    return encodeList

encodeListKnown = findEncodings(images)
print('Encoding Complete')

cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()
    imgSmall = cv2.resize(img, (0, 0), None, 0.25, 0.25)
    imgSmall = cv2.cvtColor(imgSmall, cv2.COLOR_BGR2RGB)
    
    faceCurrentFrame = face_recognition.face_locations(imgSmall)
    encodesCurrentFrame = face_recognition.face_encodings(imgSmall,faceCurrentFrame)
    
    for encodeFace,faceLocation in zip(encodesCurrentFrame,faceCurrentFrame):
        matches = face_recognition.compare_faces(encodeListKnown, encodeFace)
        FaceDistance = face_recognition.face_distance(encodeListKnown, encodeFace)
        #print(FaceDistance)
        matchIndex = np.argmin(FaceDistance)
        
        if matches[matchIndex]:
            name = classNames[matchIndex].upper()
            print(name)
            y1, x2, y2, x1 = faceLocation
            y1, x2, y2, x1 = y1*4, x2*4, y2*4, x1*4
            cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.rectangle(img, (x1, y2-35), (x2, y2), (0, 255, 0), cv2.FILLED)
            cv2.putText(img, name, (x1+6, y2-6), cv2.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 2)
            
    cv2.imshow('Webcam', img)
    
    if cv2.waitKey(1) == ord('q'):
        break

# Stoppe die Kamera und schließe alle Fenster
cap.release()
cv2.destroyAllWindows()
