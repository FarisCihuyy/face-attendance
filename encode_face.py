import os
import face_recognition
import pickle

DATASET_DIR = "dataset"
OUT_FILE = "encodings/encodings.pkl"

encodings = []
names = []

for person in os.listdir(DATASET_DIR):
    person_dir = os.path.join(DATASET_DIR, person)
    if not os.path.isdir(person_dir):
        continue
    for img_name in os.listdir(person_dir):
        img_path = os.path.join(person_dir, img_name)
        try:
            img = face_recognition.load_image_file(img_path)
            boxes = face_recognition.face_locations(img, model="hog")  # "cnn" lebih akurat tapi butuh GPU/dlib GPU
            if len(boxes) == 0:
                print("No face in", img_path)
                continue
            enc = face_recognition.face_encodings(img, boxes)[0]
            encodings.append(enc)
            names.append(person)
            print("Encoded", img_path)
        except Exception as e:
            print("Error", img_path, e)

os.makedirs(os.path.dirname(OUT_FILE), exist_ok=True)
with open(OUT_FILE, "wb") as f:
    pickle.dump({"encodings": encodings, "names": names}, f)
print("Selesai. Encodings disimpan di", OUT_FILE)
