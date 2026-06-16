"""
╔══════════════════════════════════════════════════════════╗
║       CUSTOM DATA ENCRYPTION & DECRYPTION TOOL          ║
║       Python Developer Internship Program                ║
║       Hasnain Karimain Educational Academy               ║
╚══════════════════════════════════════════════════════════╝

Features:
  - Custom multi-layer encryption algorithm
  - Password/key-based encryption
  - Timestamp on encrypted data
  - Save/Load encrypted files (TXT/JSON)
  - Encrypt/Decrypt files (not just text)
  - Error handling & modular functions
  - GUI version using Tkinter
"""

import json
import os
import base64
import datetime
import tkinter as tk
from tkinter import messagebox, filedialog, scrolledtext

# ─────────────────────────────────────────────
#  CONSTANTS
# ─────────────────────────────────────────────
ENCRYPTED_FILE = "encrypted_data.json"
SHIFT_VALUE    = 7       # Caesar cipher shift
XOR_KEY        = 42      # XOR encryption key


# ══════════════════════════════════════════════
#  MODULE 1 — CUSTOM ENCRYPTION ALGORITHM
#  Layer 1: Caesar Cipher (shift characters)
#  Layer 2: XOR Encryption
#  Layer 3: Base64 Encoding
#  Layer 4: Reverse String
# ══════════════════════════════════════════════

def caesar_encrypt(text: str, shift: int) -> str:
    """Layer 1: Shift each character by shift value."""
    result = ""
    for ch in text:
        result += chr(ord(ch) + shift)
    return result


def caesar_decrypt(text: str, shift: int) -> str:
    """Layer 1 Reverse: Shift back each character."""
    result = ""
    for ch in text:
        result += chr(ord(ch) - shift)
    return result


def xor_encrypt(text: str, key: int) -> str:
    """Layer 2: XOR each character with key."""
    return "".join(chr(ord(ch) ^ key) for ch in text)


def xor_decrypt(text: str, key: int) -> str:
    """Layer 2 Reverse: XOR is its own inverse."""
    return xor_encrypt(text, key)


def base64_encode(text: str) -> str:
    """Layer 3: Base64 encode."""
    return base64.b64encode(text.encode("latin1")).decode("utf-8")


def base64_decode(text: str) -> str:
    """Layer 3 Reverse: Base64 decode."""
    return base64.b64decode(text.encode("utf-8")).decode("latin1")


def reverse_string(text: str) -> str:
    """Layer 4: Reverse the string."""
    return text[::-1]


# ══════════════════════════════════════════════
#  MODULE 2 — PASSWORD/KEY BASED ENCRYPTION
# ══════════════════════════════════════════════

def apply_password_layer(text: str, password: str) -> str:
    """Apply password-based XOR layer using password characters."""
    result = ""
    for i, ch in enumerate(text):
        key_char = ord(password[i % len(password)])
        result += chr(ord(ch) ^ key_char)
    return result


# ══════════════════════════════════════════════
#  MODULE 3 — MAIN ENCRYPT / DECRYPT
# ══════════════════════════════════════════════

def encrypt(plain_text: str, password: str = "") -> str:
    """
    Encrypt text using 4 layers:
      1. Caesar Cipher
      2. XOR Encryption
      3. Password Layer (if password provided)
      4. Base64 Encoding
      5. Reverse String
    """
    text = plain_text
    text = caesar_encrypt(text, SHIFT_VALUE)   # Layer 1
    text = xor_encrypt(text, XOR_KEY)          # Layer 2
    if password:
        text = apply_password_layer(text, password)  # Layer 3 (optional)
    text = base64_encode(text)                 # Layer 4
    text = reverse_string(text)                # Layer 5
    return text


def decrypt(encrypted_text: str, password: str = "") -> str:
    """
    Decrypt text by reversing all layers:
      5. Reverse String
      4. Base64 Decoding
      3. Password Layer (if password provided)
      2. XOR Decryption
      1. Caesar Decryption
    """
    try:
        text = encrypted_text
        text = reverse_string(text)            # Reverse Layer 5
        text = base64_decode(text)             # Reverse Layer 4
        if password:
            text = apply_password_layer(text, password)  # Reverse Layer 3
        text = xor_decrypt(text, XOR_KEY)      # Reverse Layer 2
        text = caesar_decrypt(text, SHIFT_VALUE)  # Reverse Layer 1
        return text
    except Exception:
        return "❌ Decryption failed! Wrong password or corrupted data."


# ══════════════════════════════════════════════
#  MODULE 4 — FILE HANDLING
# ══════════════════════════════════════════════

def save_encrypted(label: str, encrypted_text: str, original_hint: str = ""):
    """Save encrypted data to JSON file with timestamp."""
    data = {}
    if os.path.exists(ENCRYPTED_FILE):
        with open(ENCRYPTED_FILE, "r") as f:
            data = json.load(f)

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    data[label] = {
        "encrypted" : encrypted_text,
        "timestamp" : timestamp,
        "hint"      : original_hint
    }

    with open(ENCRYPTED_FILE, "w") as f:
        json.dump(data, f, indent=4)

    return f"✅ Saved as '{label}' at {timestamp}"


def load_encrypted(label: str) -> dict:
    """Load encrypted data from JSON file by label."""
    if not os.path.exists(ENCRYPTED_FILE):
        return {}
    with open(ENCRYPTED_FILE, "r") as f:
        data = json.load(f)
    return data.get(label, {})


def load_all_labels() -> list:
    """Return all saved labels from JSON file."""
    if not os.path.exists(ENCRYPTED_FILE):
        return []
    with open(ENCRYPTED_FILE, "r") as f:
        data = json.load(f)
    return list(data.keys())


def encrypt_file(input_path: str, password: str = "") -> str:
    """Read a file, encrypt its content, save as .enc file."""
    try:
        with open(input_path, "r", encoding="utf-8") as f:
            content = f.read()
        encrypted = encrypt(content, password)
        output_path = input_path + ".enc"
        with open(output_path, "w") as f:
            f.write(encrypted)
        return f"✅ File encrypted and saved as: {output_path}"
    except Exception as e:
        return f"❌ Error: {e}"


def decrypt_file(input_path: str, password: str = "") -> str:
    """Read a .enc file, decrypt its content, save as .dec file."""
    try:
        with open(input_path, "r") as f:
            content = f.read()
        decrypted = decrypt(content, password)
        output_path = input_path.replace(".enc", ".dec")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(decrypted)
        return f"✅ File decrypted and saved as: {output_path}"
    except Exception as e:
        return f"❌ Error: {e}"


# ══════════════════════════════════════════════
#  MODULE 5 — CLI MENU
# ══════════════════════════════════════════════

def cli_menu():
    print("\n" + "═" * 50)
    print("   🔐  ENCRYPTION & DECRYPTION TOOL  🔐")
    print("   Hasnain Karimain Educational Academy")
    print("═" * 50)

    while True:
        print("\n─── MAIN MENU ───")
        print("1. Encrypt Text")
        print("2. Decrypt Text")
        print("3. Save Encrypted Data")
        print("4. Load & Decrypt Saved Data")
        print("5. Encrypt a File")
        print("6. Decrypt a File")
        print("7. View All Saved Labels")
        print("8. Launch GUI")
        print("9. Exit")

        choice = input("\nSelect option (1-9): ").strip()

        if choice == "1":
            text = input("Enter text to encrypt: ").strip()
            if not text:
                print("❌ Text cannot be empty.")
                continue
            pwd = input("Enter password (or press Enter to skip): ").strip()
            result = encrypt(text, pwd)
            print(f"\n🔒 Encrypted Text:\n{result}")

        elif choice == "2":
            text = input("Enter encrypted text: ").strip()
            if not text:
                print("❌ Text cannot be empty.")
                continue
            pwd = input("Enter password (or press Enter to skip): ").strip()
            result = decrypt(text, pwd)
            print(f"\n🔓 Decrypted Text:\n{result}")

        elif choice == "3":
            text = input("Enter text to encrypt and save: ").strip()
            if not text:
                print("❌ Text cannot be empty.")
                continue
            pwd   = input("Enter password (or press Enter to skip): ").strip()
            label = input("Enter a label/name for this data: ").strip()
            if not label:
                print("❌ Label cannot be empty.")
                continue
            encrypted = encrypt(text, pwd)
            msg = save_encrypted(label, encrypted)
            print(f"\n{msg}")
            print(f"🔒 Encrypted: {encrypted}")

        elif choice == "4":
            labels = load_all_labels()
            if not labels:
                print("⚠️  No saved data found.")
                continue
            print("\nSaved labels:")
            for i, l in enumerate(labels, 1):
                print(f"  {i}. {l}")
            label = input("Enter label to load: ").strip()
            entry = load_encrypted(label)
            if not entry:
                print("❌ Label not found.")
                continue
            print(f"\n📅 Saved at: {entry.get('timestamp', 'N/A')}")
            print(f"🔒 Encrypted: {entry['encrypted']}")
            pwd = input("Enter password to decrypt (or press Enter to skip): ").strip()
            result = decrypt(entry["encrypted"], pwd)
            print(f"🔓 Decrypted: {result}")

        elif choice == "5":
            path = input("Enter file path to encrypt: ").strip()
            if not os.path.exists(path):
                print("❌ File not found.")
                continue
            pwd = input("Enter password (or press Enter to skip): ").strip()
            print(encrypt_file(path, pwd))

        elif choice == "6":
            path = input("Enter .enc file path to decrypt: ").strip()
            if not os.path.exists(path):
                print("❌ File not found.")
                continue
            pwd = input("Enter password (or press Enter to skip): ").strip()
            print(decrypt_file(path, pwd))

        elif choice == "7":
            labels = load_all_labels()
            if not labels:
                print("⚠️  No saved data found.")
            else:
                print("\n📂 Saved Labels:")
                for i, l in enumerate(labels, 1):
                    entry = load_encrypted(l)
                    print(f"  {i}. {l} — {entry.get('timestamp', 'N/A')}")

        elif choice == "8":
            print("\n🖥️  Launching GUI...")
            launch_gui()

        elif choice == "9":
            print("\n👋 Goodbye! Stay secure.")
            break

        else:
            print("⚠️  Invalid choice. Enter 1-9.")


# ══════════════════════════════════════════════
#  MODULE 6 — GUI (TKINTER)
# ══════════════════════════════════════════════

def launch_gui():
    """Launch Tkinter GUI for encryption tool."""

    root = tk.Tk()
    root.title("🔐 Encryption & Decryption Tool")
    root.geometry("700x600")
    root.configure(bg="#1e1e2e")
    root.resizable(True, True)

    # ── Colors ────────────────────────────────
    BG       = "#1e1e2e"
    FG       = "#cdd6f4"
    ACCENT   = "#89b4fa"
    BTN_BG   = "#313244"
    BTN_FG   = "#cdd6f4"
    ENTRY_BG = "#313244"
    GREEN    = "#a6e3a1"
    RED      = "#f38ba8"

    # ── Title ─────────────────────────────────
    tk.Label(root, text="🔐 Encryption & Decryption Tool",
             font=("Consolas", 16, "bold"),
             bg=BG, fg=ACCENT).pack(pady=10)

    tk.Label(root, text="Hasnain Karimain Educational Academy",
             font=("Consolas", 9), bg=BG, fg=FG).pack()

    # ── Input Text ────────────────────────────
    tk.Label(root, text="Input Text:", font=("Consolas", 10, "bold"),
             bg=BG, fg=FG).pack(anchor="w", padx=20, pady=(10, 0))

    input_box = scrolledtext.ScrolledText(root, height=5, font=("Consolas", 10),
                                          bg=ENTRY_BG, fg=FG, insertbackground=FG,
                                          relief="flat", bd=5)
    input_box.pack(fill="x", padx=20, pady=5)

    # ── Password ──────────────────────────────
    pwd_frame = tk.Frame(root, bg=BG)
    pwd_frame.pack(fill="x", padx=20, pady=5)

    tk.Label(pwd_frame, text="Password (optional):",
             font=("Consolas", 10, "bold"), bg=BG, fg=FG).pack(side="left")

    pwd_entry = tk.Entry(pwd_frame, show="*", font=("Consolas", 10),
                         bg=ENTRY_BG, fg=FG, insertbackground=FG,
                         relief="flat", bd=5, width=30)
    pwd_entry.pack(side="left", padx=10)

    # ── Buttons ───────────────────────────────
    btn_frame = tk.Frame(root, bg=BG)
    btn_frame.pack(pady=10)

    def do_encrypt():
        text = input_box.get("1.0", "end").strip()
        pwd  = pwd_entry.get().strip()
        if not text:
            messagebox.showerror("Error", "Input text cannot be empty!")
            return
        result = encrypt(text, pwd)
        output_box.config(state="normal")
        output_box.delete("1.0", "end")
        output_box.insert("end", result)
        output_box.config(state="disabled")
        status_label.config(text="✅ Text Encrypted Successfully!", fg=GREEN)

    def do_decrypt():
        text = input_box.get("1.0", "end").strip()
        pwd  = pwd_entry.get().strip()
        if not text:
            messagebox.showerror("Error", "Input text cannot be empty!")
            return
        result = decrypt(text, pwd)
        output_box.config(state="normal")
        output_box.delete("1.0", "end")
        output_box.insert("end", result)
        output_box.config(state="disabled")
        if "❌" in result:
            status_label.config(text="❌ Decryption Failed!", fg=RED)
        else:
            status_label.config(text="✅ Text Decrypted Successfully!", fg=GREEN)

    def do_save():
        text = input_box.get("1.0", "end").strip()
        pwd  = pwd_entry.get().strip()
        if not text:
            messagebox.showerror("Error", "Input text cannot be empty!")
            return
        label = label_entry.get().strip()
        if not label:
            messagebox.showerror("Error", "Please enter a label!")
            return
        encrypted = encrypt(text, pwd)
        msg = save_encrypted(label, encrypted)
        status_label.config(text=msg, fg=GREEN)

    def do_load():
        label = label_entry.get().strip()
        if not label:
            messagebox.showerror("Error", "Please enter a label to load!")
            return
        entry = load_encrypted(label)
        if not entry:
            messagebox.showerror("Error", f"Label '{label}' not found!")
            return
        pwd    = pwd_entry.get().strip()
        result = decrypt(entry["encrypted"], pwd)
        output_box.config(state="normal")
        output_box.delete("1.0", "end")
        output_box.insert("end", result)
        output_box.config(state="disabled")
        status_label.config(
            text=f"✅ Loaded '{label}' — Saved at: {entry.get('timestamp','N/A')}",
            fg=GREEN)

    def do_encrypt_file():
        path = filedialog.askopenfilename(title="Select file to encrypt")
        if not path:
            return
        pwd = pwd_entry.get().strip()
        msg = encrypt_file(path, pwd)
        status_label.config(text=msg, fg=GREEN if "✅" in msg else RED)

    def do_decrypt_file():
        path = filedialog.askopenfilename(
            title="Select .enc file to decrypt",
            filetypes=[("Encrypted files", "*.enc"), ("All files", "*.*")])
        if not path:
            return
        pwd = pwd_entry.get().strip()
        msg = decrypt_file(path, pwd)
        status_label.config(text=msg, fg=GREEN if "✅" in msg else RED)

    def do_clear():
        input_box.delete("1.0", "end")
        output_box.config(state="normal")
        output_box.delete("1.0", "end")
        output_box.config(state="disabled")
        pwd_entry.delete(0, "end")
        status_label.config(text="", fg=FG)

    # Button style
    btn_cfg = dict(font=("Consolas", 10, "bold"), bg=BTN_BG, fg=BTN_FG,
                   relief="flat", padx=10, pady=6, cursor="hand2")

    tk.Button(btn_frame, text="🔒 Encrypt", command=do_encrypt,
              **btn_cfg).grid(row=0, column=0, padx=5, pady=5)
    tk.Button(btn_frame, text="🔓 Decrypt", command=do_decrypt,
              **btn_cfg).grid(row=0, column=1, padx=5, pady=5)
    tk.Button(btn_frame, text="💾 Save", command=do_save,
              **btn_cfg).grid(row=0, column=2, padx=5, pady=5)
    tk.Button(btn_frame, text="📂 Load", command=do_load,
              **btn_cfg).grid(row=0, column=3, padx=5, pady=5)
    tk.Button(btn_frame, text="📄 Encrypt File", command=do_encrypt_file,
              **btn_cfg).grid(row=1, column=0, padx=5, pady=5)
    tk.Button(btn_frame, text="📄 Decrypt File", command=do_decrypt_file,
              **btn_cfg).grid(row=1, column=1, padx=5, pady=5)
    tk.Button(btn_frame, text="🗑️ Clear", command=do_clear,
              **btn_cfg).grid(row=1, column=2, padx=5, pady=5)

    # ── Label Entry ───────────────────────────
    lbl_frame = tk.Frame(root, bg=BG)
    lbl_frame.pack(fill="x", padx=20, pady=5)

    tk.Label(lbl_frame, text="Label (for Save/Load):",
             font=("Consolas", 10, "bold"), bg=BG, fg=FG).pack(side="left")

    label_entry = tk.Entry(lbl_frame, font=("Consolas", 10),
                           bg=ENTRY_BG, fg=FG, insertbackground=FG,
                           relief="flat", bd=5, width=30)
    label_entry.pack(side="left", padx=10)

    # ── Output ────────────────────────────────
    tk.Label(root, text="Output:", font=("Consolas", 10, "bold"),
             bg=BG, fg=FG).pack(anchor="w", padx=20)

    output_box = scrolledtext.ScrolledText(root, height=5, font=("Consolas", 10),
                                           bg=ENTRY_BG, fg=GREEN,
                                           relief="flat", bd=5, state="disabled")
    output_box.pack(fill="x", padx=20, pady=5)

    # ── Status ────────────────────────────────
    status_label = tk.Label(root, text="", font=("Consolas", 9),
                             bg=BG, fg=GREEN, wraplength=650)
    status_label.pack(pady=5)

    root.mainloop()


# ─────────────────────────────────────────────
if __name__ == "__main__":
    cli_menu()
