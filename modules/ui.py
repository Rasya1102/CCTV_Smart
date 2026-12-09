import cv2
import time

class UI:
    """Kelas untuk menggambar tampilan visual di atas frame."""
    
    def __init__(self):
        # Pengaturan warna (BGR)
        self.warna_motion = (0, 255, 0)     # Hijau
        self.warna_person = (0, 0, 255)     # Merah
        
        # State overlay
        self.overlay_evidence_end = 0
        self.overlay_log_end = 0

    def trigger_overlay_evidence(self, durasi=3):
        """Kirim sinyal untuk menampilkan teks EVIDENCE SAVED."""
        self.overlay_evidence_end = time.time() + durasi
        
    def trigger_overlay_log(self, durasi=3):
        """Kirim sinyal untuk menampilkan teks LOGGED."""
        self.overlay_log_end = time.time() + durasi

    def gambar_hasil(self, frame, daftar_gerakan, daftar_manusia):
        """Gambar kotak deteksi, status utama, dan overlay."""
        
        # 1. Gambar Motion (Hijau)
        for (x, y, w, h) in daftar_gerakan:
            cv2.rectangle(frame, (x, y), (x + w, y + h), self.warna_motion, 2)
            
        # 2. Gambar Person (Merah)
        for orang in daftar_manusia:
            x1, y1, x2, y2 = orang["box"]
            conf = orang["confidence"]
            
            cv2.rectangle(frame, (x1, y1), (x2, y2), self.warna_person, 2)
            label = f"PERSON {conf:.0%}"
            cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, self.warna_person, 2)

        # 3. Status Realtime Utama
        if len(daftar_manusia) > 0:
            status = f"PERSON DETECTED ({len(daftar_manusia)})"
            warna = (0, 0, 255)    # Merah
        elif len(daftar_gerakan) > 0:
            status = "MOTION DETECTED"
            warna = (0, 165, 255)  # Oranye
        else:
            status = "MONITORING"
            warna = (0, 255, 0)    # Hijau

        cv2.putText(frame, status, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, warna, 2)

        # 4. Tampilkan Overlays jika waktunya belum habis
        waktu_sekarang = time.time()
        
        if waktu_sekarang < self.overlay_evidence_end:
            cv2.putText(frame, "EVIDENCE SAVED", (10, 60), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)  # Kuning
                        
        if waktu_sekarang < self.overlay_log_end:
            cv2.putText(frame, "LOGGED", (10, 90), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 255), 2)  # Ungu
                        
        return frame
