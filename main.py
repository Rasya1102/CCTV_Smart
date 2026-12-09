"""
Smart CCTV AI - Orchestrator (Phase 5.5)
========================================
File utama ini telah direfaktor menjadi sebuah orchestrator yang bersih.
Seluruh logika berat telah dipindahkan ke dalam direktori 'modules/'.

Tekan 'Q' pada window video untuk keluar dari program.
"""

import cv2
import sys
import os

# Import modul-modul custom yang telah dipisahkan
from modules.camera import Camera
from modules.motion_detector import MotionDetector
from modules.human_detector import HumanDetector
from modules.evidence_manager import EvidenceManager
from modules.security_logger import SecurityLogger
from modules.ui import UI

def main():
    print("=" * 50)
    print("  Smart CCTV AI - Phase 5.5 (Modular)")
    print("  Tekan 'Q' untuk keluar")
    print("=" * 50)

    # 1. Inisialisasi semua komponen
    kamera = Camera(index_kamera=0)
    motion = MotionDetector(min_area=3000)
    human_detector = HumanDetector(model_path="yolov8n.pt", confidence_min=0.5)
    evidence = EvidenceManager(folder_simpan="screenshots", cooldown_waktu=10)
    logger = SecurityLogger(folder_log="logs", file_log="security_log.csv", cooldown_person=10)
    ui = UI()

    # Log bahwa sistem dimulai
    logger.tulis("CAMERA_STARTED", "Sistem CCTV mulai beroperasi")

    # 2. Main Loop (Orchestrator)
    while True:
        # A. Baca Frame
        berhasil, frame = kamera.baca_frame()
        if not berhasil:
            print("[ERROR] Gagal membaca frame. Keluar...")
            break

        # B. Deteksi Gerakan
        daftar_gerakan = motion.deteksi(frame)
        daftar_manusia = []

        # C. Deteksi Manusia (Jika ada gerakan)
        if len(daftar_gerakan) > 0:
            daftar_manusia = human_detector.deteksi(frame)

            # Jika manusia terdeteksi
            if len(daftar_manusia) > 0:
                # D. Logging dengan cooldown
                if logger.log_person_detected(len(daftar_manusia)):
                    ui.trigger_overlay_log()

                # E. Simpan Evidence (Screenshot) dengan cooldown
                # (frame harus dikirim tanpa UI overlay/box jika ingin bersih, 
                # namun sesuai desain sebelumnya, kita simpan frame dengan bounding box.
                # Karena UI baru digambar di bawah, kita akan gambar kotak sementara atau 
                # simpan bersih. Mari kita biarkan UI yang gambar, TAPI kita perlu mengirim
                # frame yang SUDAH di gambar ke evidence manager agar boxnya ikut tersimpan.
                # Solusinya: Kita panggil UI draw SEBELUM evidence simpan.)
                pass

        # F. Gambar UI (Kotak, Status, Overlay)
        frame_tampil = ui.gambar_hasil(frame, daftar_gerakan, daftar_manusia)

        # G. Proses Evidence setelah digambar (agar box merah ikut tersimpan)
        if len(daftar_manusia) > 0:
            nama_file = evidence.simpan_bukti(frame_tampil)
            if nama_file is not None:
                logger.tulis("EVIDENCE_SAVED", f"File: {os.path.basename(nama_file)}")
                ui.trigger_overlay_evidence()
                # Karena frame_tampil sudah digambar pada iterasi ini, overlay EVIDENCE SAVED
                # baru akan muncul di frame berikutnya. Ini perilaku yang sama dengan sebelumnya.

        # H. Tampilkan di layar
        cv2.imshow("Smart CCTV AI", frame_tampil)

        # I. Cek Tombol Keluar
        tombol = cv2.waitKey(1) & 0xFF
        if tombol == ord("q") or tombol == ord("Q"):
            print("[INFO] Tombol Q ditekan.")
            break

    # 3. Cleanup
    logger.tulis("CAMERA_STOPPED", "Sistem CCTV dihentikan")
    kamera.lepas()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
