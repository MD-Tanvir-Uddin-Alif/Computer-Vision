import cv2 

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("could not open camera")
    exit()


while True:
    ret, frame =  cap.read()

    cv2.imshow('My Camere', frame)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()