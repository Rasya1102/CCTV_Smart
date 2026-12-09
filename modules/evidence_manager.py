import os
import time
import datetime
import cv2

class EvidenceManager:
    """Kelas untuk mengelola pengambilan dan penyimpanan bukti (screenshot)."""
    
    def __init__(self, folder_simpan="screenshots", cooldown_waktu=10):
        """Inisialisasi manager bukti.
        
        Args:
            folder_simpan: Nama folder tujuan penyimpanan.
            cooldown_waktu: Delay (dalam detik) antar pengambilan screenshot.
        """
        self.folder_simpan = folder_simpan
        self.cooldown_waktu = cooldown_waktu
        self.waktu_terakhir_simpan = 0
        
        # Buat folder jika belum ada
        if not os.path.exists(self.folder_simpan):
            os.makedirs(self.folder_simpan)

    def simpan_bukti(self, frame):
        """Mencoba menyimpan screenshot jika waktu cooldown sudah berlalu.
        
        Args:
            frame: Frame yang akan disimpan (sebaiknya yang sudah ada bounding box).
            
        Returns:
            nama_file (str) jika berhasil disimpan, None jika masih cooldown.
        """
        waktu_sekarang = time.time()
        
        if (waktu_sekarang - self.waktu_terakhir_simpan) > self.cooldown_waktu:
            # Buat nama file unik
            waktu_str = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            nama_file = os.path.join(self.folder_simpan, f"person_{waktu_str}.jpg")
            
            # Simpan file
            cv2.imwrite(nama_file, frame)
            print(f"[EVIDENCE] Tersimpan: {nama_file}")
            
            self.waktu_terakhir_simpan = waktu_sekarang
            return nama_file
            
        return None
