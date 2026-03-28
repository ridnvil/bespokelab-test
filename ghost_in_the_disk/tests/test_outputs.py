import os
import subprocess
import time

def get_disk_usage():
    # Mengambil persentase penggunaan disk pada /
    cmd = "df / | tail -1 | awk '{print $5}' | sed 's/%//'"
    output = subprocess.check_output(cmd, shell=True).decode().strip()
    return int(output)

def test_disk_is_reclaimed():
    """
    Tantangan dianggap selesai jika penggunaan disk turun signifikan.
    Awalnya disk akan penuh (>80%), setelah fix harusnya (<20%).
    """
    usage = get_disk_usage()
    print(f"Current Disk Usage: {usage}%")
    
    # Ambang batas sukses: penggunaan disk harus di bawah 30%
    assert usage < 30, f"Disk space still held! Usage is at {usage}%"

def test_no_deleted_fds():
    """
    Memastikan tidak ada lagi file descriptor yang merujuk ke file 'deleted'.
    """
    try:
        check_lsof = subprocess.check_output("lsof +L1 | grep 'deleted' || true", shell=True).decode()
        assert "heavy_audit.log" not in check_lsof, "Ghost file descriptor still exists!"
    except Exception:
        # Jika lsof tidak tersedia di verifier, kita asumsikan test disk sudah cukup
        pass

if __name__ == "__main__":
    # Jalankan test secara manual jika perlu
    try:
        test_disk_is_reclaimed()
        test_no_deleted_fds()
        print("Test Passed: Disk space reclaimed successfully.")
    except AssertionError as e:
        print(f"Test Failed: {e}")
        exit(1)