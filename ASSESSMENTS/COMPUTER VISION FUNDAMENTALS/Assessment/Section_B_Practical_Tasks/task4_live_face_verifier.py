import cv2
cascade=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")
if cascade.empty(): raise RuntimeError("Could not load Haar cascade.")
cap=cv2.VideoCapture(0)
if not cap.isOpened(): raise RuntimeError("Could not open default webcam.")
try:
    while True:
        ret,frame=cap.read()
        if not ret: print("Could not read webcam frame."); break
        gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        faces=cascade.detectMultiScale(gray,scaleFactor=1.1,minNeighbors=6,minSize=(80,80))
        for (x,y,w,h) in faces:
            cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
            cv2.putText(frame,"Agent Detected",(x,max(25,y-10)),cv2.FONT_HERSHEY_SIMPLEX,.7,(0,255,0),2)
        cv2.imshow("Delivery Agent Verifier",frame)
        key=cv2.waitKey(1)&0xFF
        if key==ord('s'):
            if cv2.imwrite("agent_snapshot.jpg",frame): print("Saved agent_snapshot.jpg")
        elif key==ord('q'): break
finally:
    cap.release()
    cv2.destroyAllWindows()
