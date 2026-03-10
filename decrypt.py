import os
from cryptography.fernet import Fernet

print("[+] Starting decryption process...\n")

key_file = "thekey.key"

if not os.path.exists(key_file):
    print("[-] Error: thekey.key file not found!")
    exit()

with open(key_file, "rb") as kf:
    key = kf.read()

fernet = Fernet(key)

# Same folders as ransomware
folders = []

if os.name == "nt":  # Windows
    folders = [
        os.path.expanduser("~/Desktop"),
        os.path.expanduser("~/Documents"),
        os.path.expanduser("~/Pictures"),
        os.path.expanduser("~/Downloads"),
        os.path.expanduser("~/Music"),
        os.path.expanduser("~/Videos")
    ]
elif "ANDROID_ROOT" in os.environ or os.path.exists("/sdcard"):  # Android
    folders = [
        "/sdcard/Download",
        "/sdcard/DCIM",
        "/sdcard/Pictures",
        "/sdcard/Documents",
        "/sdcard/Music",
        "/sdcard/Videos"
    ]
else:  # Linux / Kali
    folders = [
        os.path.expanduser("~/Desktop"),
        os.path.expanduser("~/Documents"),
        os.path.expanduser("~/Pictures"),
        os.path.expanduser("~/Downloads"),
        os.path.expanduser("~/Videos")
    ]

decrypted_count = 0

for folder in folders:
    if os.path.exists(folder):
        print(f"[Scanning] {folder}")
        for root, dirs, files in os.walk(folder):
            for file in files:
                file_path = os.path.join(root, file)
                # Skip our own files
                if file in ["ransomware.py", "decrypt.py", "thekey.key", "RANSOM_NOTE.txt"]:
                    continue
                try:
                    with open(file_path, "rb") as f:
                        data = f.read()
                    decrypted_data = fernet.decrypt(data)
                    with open(file_path, "wb") as f:
                        f.write(decrypted_data)
                    print(f"[Decrypted] {file_path}")
                    decrypted_count += 1
                except:
                    pass  # Skip files that can't be decrypted

print(f"\n[+] Decryption Complete!")
print(f"[+] {decrypted_count} files decrypted successfully.")
print("[+] Your files should now be accessible again.")