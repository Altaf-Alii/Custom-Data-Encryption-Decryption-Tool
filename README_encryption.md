# 🔐 Custom Data Encryption & Decryption Tool

**Python Developer Internship Program**  
Hasnain Karimain Educational Academy — Software House & Training Center

---

## 📌 Project Overview

A CLI + GUI based encryption and decryption tool built in Python that uses a custom multi-layer encryption algorithm to securely encrypt and decrypt text and files.

---

## ✅ Features

### Core Features
- Encrypt plain text using custom algorithm
- Decrypt encrypted text back to original
- Save encrypted data to JSON file with timestamp
- Load and decrypt saved data by label

### Advanced Features
- Custom multi-layer encryption (not just base64)
- Reversible encryption ↔ decryption logic
- Error handling throughout
- Modular functions (6 separate modules)
- Encryption is not easily readable

### Bonus Features
- 🔑 Password/key-based encryption layer
- 🔢 Multiple encryption layers (5 layers)
- 🕐 Timestamp on every encrypted entry
- 📄 Encrypt/Decrypt entire files
- 🖥️ GUI version using Tkinter

---

## 🔒 Encryption Algorithm (5 Layers)

| Layer | Technique | Description |
|-------|-----------|-------------|
| 1 | Caesar Cipher | Each character shifted by +7 |
| 2 | XOR Encryption | Each character XORed with key 42 |
| 3 | Password Layer | Optional — XOR with password chars |
| 4 | Base64 Encoding | Encode to base64 string |
| 5 | Reverse String | Final string is reversed |

**Decryption** reverses all 5 layers in exact opposite order.

---

## 🚀 How to Run

### Requirements
- Python 3.x (no extra libraries needed)
- Tkinter (comes built-in with Python)

### Run CLI Version
```bash
python encryption_tool.py
```

### CLI Menu Options
```
1. Encrypt Text
2. Decrypt Text
3. Save Encrypted Data
4. Load & Decrypt Saved Data
5. Encrypt a File
6. Decrypt a File
7. View All Saved Labels
8. Launch GUI
9. Exit
```

### Launch GUI
Select option **8** from CLI menu, or run directly and choose GUI.

---

## 📁 Project Structure

```
Encryption-Tool/
│
├── encryption_tool.py      ← Main Python file (CLI + GUI)
├── encrypted_data.json     ← Auto-created when data is saved
└── README.md               ← This file
```

---

## 🧠 Code Modules

| Module | Functions | Description |
|--------|-----------|-------------|
| 1 | `caesar_encrypt/decrypt` | Layer 1 — Caesar cipher |
| 2 | `xor_encrypt/decrypt` | Layer 2 — XOR encryption |
| 3 | `base64_encode/decode` | Layer 3 — Base64 encoding |
| 4 | `apply_password_layer` | Layer 4 — Password-based XOR |
| 5 | `encrypt / decrypt` | Main encrypt/decrypt functions |
| 6 | `save/load encrypted` | File handling (JSON) |
| 7 | `encrypt_file / decrypt_file` | File encryption |
| 8 | `launch_gui` | Tkinter GUI |

---

## 🖥️ GUI Features

- Dark theme interface
- Encrypt / Decrypt buttons
- Save / Load with label
- File encrypt / decrypt via file picker
- Password field
- Status messages

---

## 🎥 Demo Video

[Click here to watch Demo Video](https://drive.google.com/file/d/1CxPAzeQEzCnqpJuJGDVBcQxkjXjaKLpE/view?usp=sharing)

---

*Built with ❤️ using Python — No external libraries required*
