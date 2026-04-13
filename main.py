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


