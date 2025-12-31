import picamera
import time     
camera = picamera.PiCamera()
camera.resolution = (1024, 768)
camera.start_preview()
# Camera warm-up time
time.sleep(2)
camera.capture('foo.jpg')
camera.stop_preview()

##videp capture
camera.start_preview()
camera.start_recording('my_video.h264')
time.sleep(10)
camera.stop_recording()
camera.stop_preview()