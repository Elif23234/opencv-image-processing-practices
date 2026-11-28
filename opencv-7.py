import cv2
import mediapipe as mp

# =======================
# Trackbar callback
# =======================
def nothing(x):
    pass

# =======================
# Kamera
# =======================
cap = cv2.VideoCapture(0)

# =======================
# Trackbar penceresi
# =======================
cv2.namedWindow("Trackbars")
cv2.createTrackbar("LowerLimit", "Trackbars", 0, 467, nothing)
cv2.createTrackbar("UpperLimit", "Trackbars", 467, 467, nothing)

# =======================
# MediaPipe modülleri
# =======================
mp_face_detection = mp.solutions.face_detection
mp_face_mesh = mp.solutions.face_mesh
mp_hands = mp.solutions.hands

face_detection = mp_face_detection.FaceDetection(
    model_selection=0,
    min_detection_confidence=0.7
)

face_mesh = mp_face_mesh.FaceMesh(
    static_image_mode=False,
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

hands = mp_hands.Hands(
    max_num_hands=2,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# =======================
# Ana döngü
# =======================
while True:
    success, frame = cap.read()
    if not success:
        break

    h, w, _ = frame.shape
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    lower = cv2.getTrackbarPos("LowerLimit", "Trackbars")
    upper = cv2.getTrackbarPos("UpperLimit", "Trackbars")

    face_det_results = face_detection.process(rgb)
    face_mesh_results = face_mesh.process(rgb)
    hand_results = hands.process(rgb)

    # =======================
    # YÜZ KUTUSU (MAVİ)
    # =======================
    if face_det_results.detections:
        for det in face_det_results.detections:
            bbox = det.location_data.relative_bounding_box
            x = int(bbox.xmin * w)
            y = int(bbox.ymin * h)
            bw = int(bbox.width * w)
            bh = int(bbox.height * h)

            cv2.rectangle(
                frame,
                (x, y),
                (x + bw, y + bh),
                (255, 0, 0),
                2
            )

    # =======================
    # FACEMESH (KIRMIZI + NUMARALI)
    # =======================
    if face_mesh_results.multi_face_landmarks:
        for face in face_mesh_results.multi_face_landmarks:
            for idx, lm in enumerate(face.landmark):
                if lower <= idx <= upper:
                    cx = int(lm.x * w)
                    cy = int(lm.y * h)

                    cv2.circle(frame, (cx, cy), 1, (0, 0, 255), -1)
                    cv2.putText(
                        frame,
                        str(idx),
                        (cx, cy),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.3,
                        (0, 0, 255),
                        1
                    )

    # =======================
    # ELLER (YEŞİL + LEFT / RIGHT)
    # =======================
    if hand_results.multi_hand_landmarks:
        for hand_landmarks, hand_info in zip(
            hand_results.multi_hand_landmarks,
            hand_results.multi_handedness
        ):
            label = hand_info.classification[0].label  # Left / Right

            wrist = hand_landmarks.landmark[0]
            cx = int(wrist.x * w)
            cy = int(wrist.y * h)

            cv2.circle(frame, (cx, cy), 10, (0, 255, 0), -1)
            cv2.putText(
                frame,
                label,
                (cx + 10, cy),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

    cv2.imshow("FaceMesh + Hands + Trackbar", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()

