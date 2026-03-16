import cv2
import time

def generate_camera_frames(alert_callback):

    cap = cv2.VideoCapture(0)

    ret, frame1 = cap.read()
    ret, frame2 = cap.read()

    while True:

        diff = cv2.absdiff(frame1, frame2)
        gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
        blur = cv2.GaussianBlur(gray,(5,5),0)
        _, thresh = cv2.threshold(blur,20,255,cv2.THRESH_BINARY)

        # Detect motion
        if thresh.sum() > 1000000:

            filename = f"static/alerts_images/alert_{int(time.time())}.jpg"
            cv2.imwrite(filename, frame1)

            status = "Suspects"

            alert_callback(status, filename)

        else:
            status = "Normal"
            alert_callback(status, None)

        ret, buffer = cv2.imencode('.jpg', frame1)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

        frame1 = frame2
        ret, frame2 = cap.read()









# import cv2

# def generate_camera_frames():

#     cap = cv2.VideoCapture(0)

#     while True:

#         ret, frame = cap.read()

#         if not ret:
#             break

#         ret, buffer = cv2.imencode('.jpg', frame)
#         frame = buffer.tobytes()

#         yield (b'--frame\r\n'
#                b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')







# import cv2

# def start_camera():
#     cap = cv2.VideoCapture(0)   # 0 means default webcam

#     while True:
#         ret, frame = cap.read()

#         if not ret:
#             break

#         cv2.imshow("Security Camera", frame)

#         if cv2.waitKey(1) & 0xFF == ord('q'):
#             break

#     cap.release()
#     cv2.destroyAllWindows()
