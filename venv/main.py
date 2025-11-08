import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from modules.hash import hash_file, verify_integrity
from modules.encryption import aes_ed, rsa_ed
from modules.password import check_strenght, hash_password, verify_password
from getpass import getpass

class CryptoToolkitApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🔐 Cryptography Security Toolkit v1.0")
        self.root.geometry("800x600")
        self.root.config(bg="#f4f4f4")

        # Create Notebook (Tabs)
        self.tabControl = ttk.Notebook(self.root)

        # Tabs
        self.tab_hash = ttk.Frame(self.tabControl)
        self.tab_encrypt = ttk.Frame(self.tabControl)
        self.tab_password = ttk.Frame(self.tabControl)

        self.tabControl.add(self.tab_hash, text="File Hashing & Integrity")
        self.tabControl.add(self.tab_encrypt, text="Encryption / Decryption")
        self.tabControl.add(self.tab_password, text="Password Tools")
        self.tabControl.pack(expand=1, fill="both")

        # Initialize each tab
        self.init_hash_tab()
        self.init_encrypt_tab()
        self.init_password_tab()

    # ========================= HASH TAB =========================
    def init_hash_tab(self):
        frame = ttk.Frame(self.tab_hash, padding=20)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="Select a file to hash:", font=("Segoe UI", 11)).pack(anchor="w")
        file_frame = ttk.Frame(frame)
        file_frame.pack(fill="x", pady=5)

        self.file_path = tk.StringVar()
        ttk.Entry(file_frame, textvariable=self.file_path, width=60).pack(side="left", padx=(0, 10))
        ttk.Button(file_frame, text="Browse", command=self.browse_file).pack(side="left")

        ttk.Button(frame, text="Generate Hash", command=self.do_hash).pack(pady=10)
        self.hash_output = scrolledtext.ScrolledText(frame, height=8, wrap=tk.WORD)
        self.hash_output.pack(fill="both", expand=True)

        ttk.Separator(frame, orient="horizontal").pack(fill="x", pady=15)

        # Verify Integrity Section
        ttk.Label(frame, text="Verify Integrity (Compare two files):", font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=5)
        verify_frame = ttk.Frame(frame)
        verify_frame.pack(fill="x")

        self.file1 = tk.StringVar()
        self.file2 = tk.StringVar()

        ttk.Entry(verify_frame, textvariable=self.file1, width=35).pack(side="left", padx=5)
        ttk.Button(verify_frame, text="File 1", command=lambda: self.browse_file(self.file1)).pack(side="left")
        ttk.Entry(verify_frame, textvariable=self.file2, width=35).pack(side="left", padx=5)
        ttk.Button(verify_frame, text="File 2", command=lambda: self.browse_file(self.file2)).pack(side="left")

        ttk.Button(frame, text="Verify Integrity", command=self.do_verify).pack(pady=10)

    def browse_file(self, var=None):
        path = filedialog.askopenfilename()
        if path:
            if var:
                var.set(path)
            else:
                self.file_path.set(path)

    def do_hash(self):
        try:
            file = self.file_path.get()
            if not file:
                messagebox.showwarning("Warning", "Please select a file.")
                return
            result = hash_file(file)
            self.hash_output.delete(1.0, tk.END)
            self.hash_output.insert(tk.END, f"SHA-256 Hash:\n{result}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def do_verify(self):
        try:
            if not self.file1.get() or not self.file2.get():
                messagebox.showwarning("Warning", "Please select both files.")
                return
            result = verify_integrity(self.file1.get(), self.file2.get())
            messagebox.showinfo("Verification Result", result)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ========================= ENCRYPT TAB =========================
    def init_encrypt_tab(self):
        frame = ttk.Frame(self.tab_encrypt, padding=20)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="Message for Encryption/Decryption:", font=("Segoe UI", 11)).pack(anchor="w")
        self.msg_entry = tk.Text(frame, height=5, wrap=tk.WORD)
        self.msg_entry.pack(fill="x", pady=5)

        btn_frame = ttk.Frame(frame)
        btn_frame.pack(pady=10)
        ttk.Button(btn_frame, text="AES Encrypt/Decrypt", command=self.do_aes).pack(side="left", padx=10)
        ttk.Button(btn_frame, text="RSA Encrypt/Decrypt", command=self.do_rsa).pack(side="left", padx=10)

        self.enc_output = scrolledtext.ScrolledText(frame, height=12, wrap=tk.WORD)
        self.enc_output.pack(fill="both", expand=True)

    def do_aes(self):
        try:
            msg = self.msg_entry.get("1.0", tk.END).strip()
            if not msg:
                messagebox.showwarning("Warning", "Enter a message.")
                return
            key, ciphertext, plaintext = aes_ed(msg)
            self.enc_output.delete(1.0, tk.END)
            self.enc_output.insert(tk.END, f"AES Key:\n{key}\n\nCiphertext:\n{ciphertext}\n\nPlaintext:\n{plaintext}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def do_rsa(self):
        try:
            msg = self.msg_entry.get("1.0", tk.END).strip()
            if not msg:
                messagebox.showwarning("Warning", "Enter a message.")
                return
            ciphertext, plaintext = rsa_ed(msg)
            self.enc_output.delete(1.0, tk.END)
            self.enc_output.insert(tk.END, f"Ciphertext:\n{ciphertext}\n\nPlaintext:\n{plaintext}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ========================= PASSWORD TAB =========================
    def init_password_tab(self):
        frame = ttk.Frame(self.tab_password, padding=20)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="Enter a password to check strength:", font=("Segoe UI", 11)).pack(anchor="w")
        self.password_entry = ttk.Entry(frame, show="*", width=40)
        self.password_entry.pack(pady=5)
        ttk.Button(frame, text="Check Strength", command=self.check_strength).pack(pady=5)

        self.strength_label = ttk.Label(frame, text="", foreground="blue", font=("Segoe UI", 10))
        self.strength_label.pack()

        ttk.Button(frame, text="Hash Password", command=self.hash_password_action).pack(pady=10)
        self.hash_output_pw = scrolledtext.ScrolledText(frame, height=10, wrap=tk.WORD)
        self.hash_output_pw.pack(fill="both", expand=True)

    def check_strength(self):
        pwd = self.password_entry.get()
        if not pwd:
            messagebox.showwarning("Warning", "Enter a password.")
            return
        strength = check_strenght(pwd)
        self.strength_label.config(text=f"Strength: {strength}")

    def hash_password_action(self):
        pwd = self.password_entry.get()
        if not pwd:
            messagebox.showwarning("Warning", "Enter a password.")
            return
        hashed_pw = hash_password(pwd)
        self.hash_output_pw.delete(1.0, tk.END)
        self.hash_output_pw.insert(tk.END, f"Hashed Password:\n{hashed_pw}")
        attempt = getpass("Re-enter password for verification: ")
        result = verify_password(attempt, hashed_pw)
        messagebox.showinfo("Verification", result)

# Run the App
if __name__ == "__main__":
    root = tk.Tk()
    style = ttk.Style()
    style.theme_use("clam")  
    app = CryptoToolkitApp(root)
    root.mainloop()
