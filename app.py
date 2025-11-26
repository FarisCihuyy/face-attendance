import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os
import threading

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def run_script(script_name):
    def task():
        try:
            script_path = os.path.join(BASE_DIR, script_name)
            subprocess.run([sys.executable, script_path])
        except Exception as e:
            messagebox.showerror("Error", f"Gagal menjalankan {script_name}\n{e}")

    threading.Thread(target=task, daemon=True).start()


def capture_dataset():
    run_script("capture_dataset.py")


def encode_face():
    run_script("encode_face.py")


def recognize_attendance():
    def task():
        script_path = os.path.join(BASE_DIR, "recognize_attendance.py")

        proc = subprocess.Popen(
            [sys.executable, script_path],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1
        )

        for line in proc.stdout:
            line = line.strip()
            print("OUT:", line)

            if line.startswith("DETECTED:"):
                name = line.split(":", 1)[1]
                root.after(0, lambda: show_detected_ui(name))

        proc.wait()

    threading.Thread(target=task, daemon=True).start()


def show_detected_ui(name):
    main_frame.pack_forget()
    detected_name_label.config(text=name)
    detected_frame.pack(fill="both", expand=True)


def back_to_main():
    detected_frame.pack_forget()
    main_frame.pack(fill="both", expand=True)


def on_enter(e, button, color):
    button['background'] = color


def on_leave(e, button, color):
    button['background'] = color


# ==== UI ROOT ====
root = tk.Tk()
root.title("Face Attendance System")
root.geometry("500x650")
root.resizable(False, False)
root.configure(bg="#0F172A")

# ============================================================
# 🔹 FRAME UTAMA
# ============================================================
main_frame = tk.Frame(root, bg="#0F172A")
main_frame.pack(fill="both", expand=True)

# Header dengan gradient effect (simulasi)
header_frame = tk.Frame(main_frame, bg="#1E293B", height=120)
header_frame.pack(fill="x", pady=(0, 20))
header_frame.pack_propagate(False)

# Icon/Logo placeholder
icon_label = tk.Label(
    header_frame,
    text="👤",
    font=("Arial", 48),
    bg="#1E293B",
    fg="#60A5FA"
)
icon_label.pack(pady=(15, 5))

title = tk.Label(
    header_frame,
    text="Face Attendance System",
    font=("Arial", 18, "bold"),
    bg="#1E293B",
    fg="white"
)
title.pack()

# Container untuk buttons
btn_container = tk.Frame(main_frame, bg="#0F172A")
btn_container.pack(pady=20)

# Button 1: Capture Dataset
btn1_frame = tk.Frame(btn_container, bg="#10B981", bd=0, highlightthickness=0)
btn1_frame.pack(pady=12, padx=40, fill="x")

btn1 = tk.Button(
    btn1_frame,
    text="📸  Capture Dataset",
    font=("Arial", 14, "bold"),
    bg="#10B981",
    fg="white",
    activebackground="#059669",
    activeforeground="white",
    bd=0,
    cursor="hand2",
    command=capture_dataset,
    height=2,
    width=25
)
btn1.pack(padx=2, pady=2)
btn1.bind("<Enter>", lambda e: on_enter(e, btn1, "#059669"))
btn1.bind("<Leave>", lambda e: on_leave(e, btn1, "#10B981"))

btn1_desc = tk.Label(
    btn_container,
    text="Ambil foto wajah untuk dataset",
    font=("Arial", 9),
    bg="#0F172A",
    fg="#94A3B8"
)
btn1_desc.pack()

# Button 2: Encode Face
btn2_frame = tk.Frame(btn_container, bg="#3B82F6", bd=0, highlightthickness=0)
btn2_frame.pack(pady=12, padx=40, fill="x")

btn2 = tk.Button(
    btn2_frame,
    text="🔐  Encode Face",
    font=("Arial", 14, "bold"),
    bg="#3B82F6",
    fg="white",
    activebackground="#2563EB",
    activeforeground="white",
    bd=0,
    cursor="hand2",
    command=encode_face,
    height=2,
    width=25
)
btn2.pack(padx=2, pady=2)
btn2.bind("<Enter>", lambda e: on_enter(e, btn2, "#2563EB"))
btn2.bind("<Leave>", lambda e: on_leave(e, btn2, "#3B82F6"))

btn2_desc = tk.Label(
    btn_container,
    text="Proses encoding data wajah",
    font=("Arial", 9),
    bg="#0F172A",
    fg="#94A3B8"
)
btn2_desc.pack()

# Button 3: Recognize Attendance
btn3_frame = tk.Frame(btn_container, bg="#F59E0B", bd=0, highlightthickness=0)
btn3_frame.pack(pady=12, padx=40, fill="x")

btn3 = tk.Button(
    btn3_frame,
    text="🎯  Recognize Attendance",
    font=("Arial", 14, "bold"),
    bg="#F59E0B",
    fg="white",
    activebackground="#D97706",
    activeforeground="white",
    bd=0,
    cursor="hand2",
    command=recognize_attendance,
    height=2,
    width=25
)
btn3.pack(padx=2, pady=2)
btn3.bind("<Enter>", lambda e: on_enter(e, btn3, "#D97706"))
btn3.bind("<Leave>", lambda e: on_leave(e, btn3, "#F59E0B"))

btn3_desc = tk.Label(
    btn_container,
    text="Mulai deteksi kehadiran",
    font=("Arial", 9),
    bg="#0F172A",
    fg="#94A3B8"
)
btn3_desc.pack()

# Status bar
status_frame = tk.Frame(main_frame, bg="#1E293B", height=60)
status_frame.pack(side="bottom", fill="x")
status_frame.pack_propagate(False)

status_label = tk.Label(
    status_frame,
    text="⏳ Menunggu deteksi...",
    font=("Arial", 11),
    bg="#1E293B",
    fg="#94A3B8"
)
status_label.pack(pady=20)


# ============================================================
# 🔹 FRAME DETEKSI SUKSES
# ============================================================
detected_frame = tk.Frame(root, bg="#0F172A")

# Success animation area
success_header = tk.Frame(detected_frame, bg="#1E293B", height=150)
success_header.pack(fill="x", pady=(0, 30))
success_header.pack_propagate(False)

checkmark_label = tk.Label(
    success_header,
    text="✓",
    font=("Arial", 72, "bold"),
    bg="#1E293B",
    fg="#10B981"
)
checkmark_label.pack(pady=(20, 0))

detected_title = tk.Label(
    success_header,
    text="Wajah Berhasil Dikenali!",
    font=("Arial", 16, "bold"),
    bg="#1E293B",
    fg="white"
)
detected_title.pack()

# Info card
info_card = tk.Frame(detected_frame, bg="#1E293B")
info_card.pack(pady=20, padx=40, fill="x")

name_title_label = tk.Label(
    info_card,
    text="Nama:",
    font=("Arial", 12),
    bg="#1E293B",
    fg="#94A3B8"
)
name_title_label.pack(pady=(20, 5))

detected_name_label = tk.Label(
    info_card,
    text="",
    font=("Arial", 24, "bold"),
    bg="#1E293B",
    fg="#60A5FA"
)
detected_name_label.pack(pady=(0, 20))

# Divider
divider = tk.Frame(info_card, bg="#334155", height=1)
divider.pack(fill="x", padx=20, pady=10)

time_label = tk.Label(
    info_card,
    text="Status: Kehadiran tercatat",
    font=("Arial", 11),
    bg="#1E293B",
    fg="#10B981"
)
time_label.pack(pady=(10, 20))

# Back button
back_btn = tk.Button(
    detected_frame,
    text="← Kembali ke Menu",
    font=("Arial", 13, "bold"),
    bg="#475569",
    fg="white",
    activebackground="#334155",
    activeforeground="white",
    bd=0,
    cursor="hand2",
    width=20,
    height=2,
    command=back_to_main
)
back_btn.pack(pady=30)
back_btn.bind("<Enter>", lambda e: on_enter(e, back_btn, "#334155"))
back_btn.bind("<Leave>", lambda e: on_leave(e, back_btn, "#475569"))

root.mainloop()