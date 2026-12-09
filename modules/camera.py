import cv2
import sys

class Camera:
    """Kelas untuk mengelola koneksi dan pembacaan webcam."""
    
    def __init__(self, index_kamera=0):
        """Inisialisasi kamera.
        
        Args:
            index_kamera: Indeks kamera (default 0 untuk webcam bawaan).
        """
        self.kamera = cv2.VideoCapture(index_kamera)
        
        if not self.kamera.isOpened():
            print("[ERROR] Kamera tidak dapat dibuka!")
            print("Pastikan webcam tersedia dan tidak digunakan aplikasi lain.")
            sys.exit(1)
            
        print("[INFO] Kamera berhasil dibuka.")

    def baca_frame(self):
        """Membaca satu frame dari kamera.
        
        Returns:
            berhasil: Boolean yang menandakan apakah frame berhasil dibaca.
            frame: Gambar frame (BGR) dari kamera.
        """
        berhasil, frame = self.kamera.read()
        return berhasil, frame

    def lepas(self):
        """Melepas sumber daya kamera saat selesai."""
        self.kamera.release()
        print("[INFO] Kamera berhasil dilepas.")
