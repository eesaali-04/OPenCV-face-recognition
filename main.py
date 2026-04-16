import cv2
import os

haar_file = 'haarcascade_frontalface_default.xml'

datasets = 'datasets'
sub_data = 'eesa'
# Create the directory for storing the images if it does not exist

path = os.path.join(datasets,sub_data)
if not os.path.isdir(path):
    os.makedirs(path)
    
(width,height) = (130,100)

face_cascade = cv2.CascadeClassifier(haar_file)
webcam = cv2.VideoCapture(0)

count = 1
while count <= 50:
    ret,img = webcam.read()
    if not ret:
        print('Failed to access camera')
        break

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray,1.3,4)

    # Check if the faces are detected
    if len (faces) > 0:
        for x,y,w,h in faces:
            cv2.rectangle(img,(x,y),(x + w,y + h),(200,0,0),2)
            face = gray[y:y + h,x:x + w]
            face_resize = cv2.resize(face,(width,height))
            cv2.imwrite(os.path.join(path,f'{count}.png'),face_resize)
            count +=1
    cv2.imshow('Face recognition',img)
    key = cv2.waitKey(10)
    if key == 27:
        break
webcam.release()
cv2.destroyAllWindows()    