import cv2
#for picture and video utilization
cap = cv2.VideoCapture(0)
#open connection /capture to main webcam 0 = default camera
while True:
  #infinity loop to capture frame from camera
  ret, frame = cap.read()
  #read one frame from camera return = t/f. frame = picture
  if not ret:
    break
  #if fail read frame / out of loop (break)
  cv2.imshow('life feed', frame)
  #show frame title: live feed (window name)
  if cv2.waitKey(1) & 0xFF == ord('q'): #quit button
    break
cap.release() #return camera if finish, so that other app can use
cv2.destroyAllWindows() #close windows open cv
