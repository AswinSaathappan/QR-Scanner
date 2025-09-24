import cv2
import webbrowser

# Load QRCode detector
detector = cv2.QRCodeDetector()
cap = cv2.VideoCapture(0)

opened_links = set()  # to avoid repeatedly opening the same link

while True:
    ret, frame = cap.read()
    if not ret:
        break

    data, bbox, _ = detector.detectAndDecode(frame)

    if bbox is not None:
        bbox = bbox.astype(int)
        for i in range(len(bbox)):
            pt1 = tuple(bbox[i][0])
            pt2 = tuple(bbox[(i+1) % len(bbox)][0])
            cv2.line(frame, pt1, pt2, (0,255,0), 2)

        if data:
            cv2.putText(frame, data, (50,50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,0,0), 2)
            
            # Open link in browser if not opened already
            if data not in opened_links and data.startswith("http"):
                webbrowser.open(data)
                opened_links.add(data)

    cv2.imshow("QR Scanner", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
