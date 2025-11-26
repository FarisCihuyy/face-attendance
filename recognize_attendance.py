import cv2
import face_recognition
import pickle
import os
import pandas as pd
from datetime import datetime

ENCODINGS_FILE = "encodings/encodings.pkl"
LOG_FILE = "attendance.csv"

# Load known encodings
with open(ENCODINGS_FILE, "rb") as f:
    data = pickle.load(f)
known_encodings = data["encodings"]
known_names = data["names"]

# Load log
if os.path.exists(LOG_FILE):
    df_log = pd.read_csv(LOG_FILE)
else:
    df_log = pd.DataFrame(columns=["timestamp", "name", "event", "note"])

def mark_attendance(name, event="IN"):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    global df_log

    # Hindari duplikasi dalam 30 detik
    last_same = df_log[(df_log["name"] == name) & (df_log["event"] == event)]
    if not last_same.empty:
        last_ts = pd.to_datetime(last_same.iloc[-1]["timestamp"])
        if (pd.to_datetime(now) - last_ts).total_seconds() < 30:
            return  # skip duplicate

    new_entry = pd.DataFrame([{
        "timestamp": now,
        "name": name,
        "event": event,
        "note": ""
    }])
    df_log = pd.concat([df_log, new_entry], ignore_index=True)
    df_log.to_csv(LOG_FILE, index=False)

    # print normal log ke console
    print(f"{now} - {name} - {event}", flush=True)


# ============================
# 🔥 Tambahan penting untuk UI
# ============================
def notify_ui(name):
    """
    Kirim pesan ke Tkinter UI agar label berubah.
    Formatnya: DETECTED:NAMA
    """
    print(f"DETECTED:{name}", flush=True)


# Buka kamera
cam = cv2.VideoCapture(0)
process_frame = True

while True:
    ret, frame = cam.read()
    if not ret:
        break

    # Resize untuk mempercepat proses
    small = cv2.resize(frame, (0, 0), fx=0.5, fy=0.5)
    rgb_small = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)

    if process_frame:
        boxes = face_recognition.face_locations(rgb_small)
        encs = face_recognition.face_encodings(rgb_small, boxes)
        names = []
        similarities = []

        for enc in encs:
            matches = face_recognition.compare_faces(known_encodings, enc, tolerance=0.45)
            face_dist = face_recognition.face_distance(known_encodings, enc)

            if len(face_dist) > 0:
                best_idx = face_dist.argmin()
                similarity = (1 - face_dist[best_idx]) * 100
                if matches[best_idx]:
                    name = known_names[best_idx]
                else:
                    name = "Unknown"
            else:
                name = "Unknown"
                similarity = 0

            names.append(name)
            similarities.append(similarity)

            print(f"Detected {name} - Similarity: {similarity:.2f}%", flush=True)

            # Jika wajah dikenali valid
            if name != "Unknown" and similarity > 80:
                mark_attendance(name)

                # 🔥 Kirim pesan ke Tkinter UI
                notify_ui(name)

    process_frame = not process_frame

    # Gambar kotak dan nama di layar
    for (top, right, bottom, left), name, sim in zip(boxes, names, similarities):
        top *= 2; right *= 2; bottom *= 2; left *= 2
        cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
        text = f"{name} ({sim:.1f}%)"
        cv2.putText(frame, text, (left, top - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

    cv2.imshow("Face Attendance", frame)
    key = cv2.waitKey(1)
    if key % 256 == 27:  # ESC
        break

cam.release()
cv2.destroyAllWindows()
