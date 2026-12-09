import os
import csv
import time
import datetime

class SecurityLogger:
    """Kelas untuk mencatat log kejadian ke dalam format CSV."""
    
    def __init__(self, folder_log="logs", file_log="security_log.csv", cooldown_person=10):
        """Inisialisasi logger keamanan.
        
        Args:
            folder_log: Folder tempat penyimpanan log.
            file_log: Nama file CSV log.
            cooldown_person: Cooldown (detik) khusus untuk log deteksi orang.
        """
        self.folder_log = folder_log
        self.file_log = file_log
        self.filepath = os.path.join(folder_log, file_log)
        self.cooldown_person = cooldown_person
        self.waktu_terakhir_log_person = 0
        
        if not os.path.exists(self.folder_log):
            os.makedirs(self.folder_log)

    def tulis(self, event, details=""):
        """Tulis event ke log secara langsung."""
        file_exists = os.path.isfile(self.filepath)
        waktu_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        with open(self.filepath, mode='a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            # Buat header jika file baru
            if not file_exists:
                writer.writerow(["Timestamp", "Event", "Details"])
                
            writer.writerow([waktu_str, event, details])
            
        print(f"[LOG] {waktu_str} | {event} | {details}")

    def log_person_detected(self, jumlah_orang):
        """Tulis log penemuan orang dengan mekanisme cooldown.
        
        Returns:
            Boolean True jika berhasil di-log, False jika terpotong cooldown.
        """
        waktu_sekarang = time.time()
        if (waktu_sekarang - self.waktu_terakhir_log_person) > self.cooldown_person:
            self.tulis("PERSON_DETECTED", f"Terdeteksi {jumlah_orang} orang")
            self.waktu_terakhir_log_person = waktu_sekarang
            return True
            
        return False
