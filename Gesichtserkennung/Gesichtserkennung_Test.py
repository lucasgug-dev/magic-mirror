import cv2
import numpy as np
import face_recognition

imgTheRock = face_recognition.load_image_file('Bilder/TheRock.jpg')
imgTheRock = cv2.cvtColor(imgTheRock, cv2.COLOR_BGR2RGB)
imgTest = face_recognition.load_image_file('Bilder/Heath.jpg')
imgTest = cv2.cvtColor(imgTest, cv2.COLOR_BGR2RGB)

faceLocation = face_recognition.face_locations(imgTheRock)[0]
encodeTheRock = face_recognition.face_encodings(imgTheRock)[0]
cv2.rectangle(imgTheRock, (faceLocation[3], faceLocation[0]), (faceLocation[1], faceLocation[2]), (255, 0, 255), 2)

faceLocationTest = face_recognition.face_locations(imgTest)[0]
encodeTest= face_recognition.face_encodings(imgTest)[0]
cv2.rectangle(imgTest, (faceLocation[3], faceLocation[0]), (faceLocation[1], faceLocation[2]), (255, 0, 255), 2)

results = face_recognition.compare_faces([encodeTheRock], encodeTest)
faceDisstance = face_recognition.face_distance([encodeTheRock], encodeTest)
print(results, faceDisstance)
cv2.putText(imgTest, f'{results} {round(faceDisstance[0], 2)}', (50, 50), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 255), 2)

cv2.imshow('The Rock', imgTheRock)
cv2.imshow('Test', imgTest)
cv2.waitKey(0)