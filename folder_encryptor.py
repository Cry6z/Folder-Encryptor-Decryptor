import os
from tkinter import Tk, Label, Button, filedialog, messagebox
from cryptography.fernet import Fernet

# =========================
# 🔑 Key Handling
# =========================
def generate_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)

def load_key():
    if not os.path.exists("secret.key"):
        generate_key()
    return open("secret.key", "rb").read()

# =========================
# 🔒 Encrypt & Decrypt
# =========================
def encrypt_file(file_path, fernet):
    with open(file_path, "rb") as f:
        data = f.read()
    encrypted = fernet.encrypt(data)
    with open(file_path + ".encrypted", "wb") as f:
        f.write(encrypted)
    os.remove(file_path)

def decrypt_file(file_path, fernet):
    with open(file_path, "rb") as f:
        data = f.read()
    decrypted = fernet.decrypt(data)
    original_path = file_path.replace(".encrypted", "")
    with open(original_path, "wb") as f:
        f.write(decrypted)
    os.remove(file_path)

def process_folder(folder_path, mode):
    key = load_key()
    fernet = Fernet(key)

    processed_files = []
    for root, _, files in os.walk(folder_path):
        for file in files:
            file_path = os.path.join(root, file)

            # skip key file
            if file == "secret.key":
                continue

            try:
                if mode == "encrypt" and not file.endswith(".encrypted"):
                    encrypt_file(file_path, fernet)
                    processed_files.append(file)
                elif mode == "decrypt" and file.endswith(".encrypted"):
                    decrypt_file(file_path, fernet)
                    processed_files.append(file)
            except Exception as e:
                print(f"Error on {file}: {e}")

    return processed_files

# =========================
# 🎨 GUI
# =========================
class BatchEncryptorGUI:
    def __init__(self, master):
        self.master = master
        master.title("🔐 Batch Encryptor/Decryptor")
        master.geometry("400x200")

        self.label = Label(master, text="Pilih folder untuk Encrypt/Decrypt", font=("Arial", 12))
        self.label.pack(pady=20)

        self.encrypt_button = Button(master, text="Encrypt All", width=15, command=self.encrypt_all)
        self.encrypt_button.pack(pady=5)

        self.decrypt_button = Button(master, text="Decrypt All", width=15, command=self.decrypt_all)
        self.decrypt_button.pack(pady=5)

    def encrypt_all(self):
        folder = filedialog.askdirectory()
        if folder:
            files = process_folder(folder, "encrypt")
            messagebox.showinfo("Sukses", f"{len(files)} file terenkripsi!")

    def decrypt_all(self):
        folder = filedialog.askdirectory()
        if folder:
            files = process_folder(folder, "decrypt")
            messagebox.showinfo("Sukses", f"{len(files)} file terdekripsi!")


if __name__ == "__main__":
    root = Tk()
    gui = BatchEncryptorGUI(root)
    root.mainloop()
