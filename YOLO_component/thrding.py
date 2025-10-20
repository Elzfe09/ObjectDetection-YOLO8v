
# example async frame capture
from threading import Thread
import cv2


class VideoStream:
  def __init__(self, src = 0):
    self.cap = cv2.VideoCapture(src)
    self.ret, self.frame =self.cap.read()
    self.running = True
    Thread(target = self.update, daemon = True).start()

  def update(self):
    while self.running:
      self.ret, self.frame = self.cap.read()

  def read(self):
    return self.frame

stream = VideoStream(0)
while True:
  frame = stream.read()
  cv2.imshow('async stream', frame)
  if cv2.waitKey(1) & 0xFF == ord('q'):
    break