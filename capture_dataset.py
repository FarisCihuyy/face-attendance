import cv2
import os
import time

# Gunakan Haar Cascade bawaan OpenCV untuk deteksi wajah
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

def capture_for_person(name, samples=20, out_dir="dataset"):
    person_dir = os.path.join(out_dir, name)
    os.makedirs(person_dir, exist_ok=True)

    cam = cv2.VideoCapture(0)
    print("Tekan SPACE untuk ambil foto, ESC untuk keluar.")
    count = 0

    while True:
        ret, frame = cam.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        # Gambar rectangle di wajah yang terdeteksi
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        # Tampilkan jumlah dan panduan
        cv2.putText(frame, f"{name} - {count}/{samples}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        cv2.imshow("Capture Dataset - Tekan SPACE", frame)

        k = cv2.waitKey(1)
        if k % 256 == 27:  # ESC
            print("Keluar.")
            break
        elif k % 256 == 32:  # SPACE ditekan
            if len(faces) == 0:
                print("Wajah tidak terdeteksi, coba lagi.")
                continue

            # Ambil wajah pertama yang terdeteksi
            (x, y, w, h) = faces[0]
            face_crop = frame[y:y + h, x:x + w]
            filename = os.path.join(person_dir, f"{int(time.time())}_{count}.jpg")
            cv2.imwrite(filename, face_crop)
            print("Saved:", filename)
            count += 1

            if count >= samples:
                print("Selesai untuk", name)
                break

    cam.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    name = input("Nama (tanpa spasi): ").strip()
    capture_for_person(name, samples=20)
