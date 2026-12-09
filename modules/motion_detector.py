import cv2

class MotionDetector:
    """Kelas untuk mendeteksi gerakan menggunakan Background Subtraction."""
    
    def __init__(self, min_area=3000, blur_size=(21, 21)):
        """Inisialisasi detektor gerakan.
        
        Args:
            min_area: Luas minimum contour agar dianggap gerakan.
            blur_size: Ukuran kernel Gaussian Blur (harus ganjil).
        """
        self.min_area = min_area
        self.blur_size = blur_size
        
        # Buat MOG2 Subtractor
        self.detektor = cv2.createBackgroundSubtractorMOG2(
            history=500,
            varThreshold=50,
            detectShadows=False
        )
        print("[INFO] Motion Detector aktif.")

    def deteksi(self, frame):
        """Mendeteksi gerakan pada frame.
        
        Args:
            frame: Gambar frame dari kamera.
            
        Returns:
            daftar_gerakan: List of bounding box (x, y, w, h) dari area yang bergerak.
        """
        # 1. Blur untuk mengurangi noise
        frame_blur = cv2.GaussianBlur(frame, self.blur_size, 0)

        # 2. Background subtraction -> foreground mask
        mask = self.detektor.apply(frame_blur)

        # 3. Morphological operations untuk membersihkan noise kecil
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
        mask = cv2.erode(mask, kernel, iterations=1)
        mask = cv2.dilate(mask, kernel, iterations=2)

        # 4. Cari contour dari mask
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        # 5. Filter berdasarkan luas area
        daftar_gerakan = []
        for contour in contours:
            if cv2.contourArea(contour) >= self.min_area:
                daftar_gerakan.append(cv2.boundingRect(contour))

        return daftar_gerakan
