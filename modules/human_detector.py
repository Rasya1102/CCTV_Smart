from ultralytics import YOLO

class HumanDetector:
    """Kelas untuk mendeteksi manusia menggunakan YOLOv8."""
    
    def __init__(self, model_path="yolov8n.pt", confidence_min=0.5):
        """Inisialisasi model YOLO.
        
        Args:
            model_path: Path atau nama model YOLO (default yolov8n.pt).
            confidence_min: Batas minimum confidence (0.0 - 1.0).
        """
        self.confidence_min = confidence_min
        self.kelas_person = 0  # ID kelas "person" di COCO dataset
        
        print("[INFO] Memuat model YOLOv8n...")
        self.model = YOLO(model_path)
        print("[INFO] Model YOLO berhasil dimuat.")

    def deteksi(self, frame):
        """Mendeteksi manusia pada frame.
        
        Args:
            frame: Gambar frame dari kamera.
            
        Returns:
            daftar_manusia: List of dict berisi 'box' (x1, y1, x2, y2) dan 'confidence'.
        """
        # Jalankan YOLO
        hasil = self.model(frame, verbose=False, conf=self.confidence_min)
        
        daftar_manusia = []
        for result in hasil:
            for box in result.boxes:
                # Ambil kelas
                kelas = int(box.cls[0])
                
                # Filter hanya orang
                if kelas == self.kelas_person:
                    x1, y1, x2, y2 = box.xyxy[0].cpu().numpy().astype(int)
                    confidence = float(box.conf[0])
                    
                    daftar_manusia.append({
                        "box": (x1, y1, x2, y2),
                        "confidence": confidence
                    })
                    
        return daftar_manusia
