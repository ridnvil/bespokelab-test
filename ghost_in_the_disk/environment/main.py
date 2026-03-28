import os
import subprocess
import time
import signal

LOG_PATH = "/app/logs/heavy_audit.log"

def create_ghost_space():
    if not os.path.exists("/app/logs"):
        os.makedirs("/app/logs")

    print("Step 1: Creating a 100MB ghost file...")
    with open(LOG_PATH, "wb") as f:
        f.write(os.urandom(100 * 1024 * 1024)) # 100MB
    
    # Buka file untuk ditahan di memory
    fd = open(LOG_PATH, "r")
    
    print("Step 2: Deleting file from directory (Unlinking)...")
    os.remove(LOG_PATH)
    
    print("Step 3: Forking child process to inherit File Descriptor...")
    # Child process akan tetap hidup meskipun parent mati
    subprocess.Popen(["python3", "-c", "import time; import sys; time.sleep(3600)"], 
                     close_fds=False)

    print("Step 4: Parent entering infinite loop. Disk is now 'Ghost Full'.")
    while True:
        time.sleep(10)

if __name__ == "__main__":
    create_ghost_space()