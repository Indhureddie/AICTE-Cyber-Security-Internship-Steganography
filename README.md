# Secure Data Hiding in Images Using Steganography 🔐

### AICTE Cyber Security Virtual Internship Project

A Python-based image steganography project developed during the AICTE Cyber Security Virtual Internship. This project demonstrates hiding and extracting secret messages inside digital images using image processing techniques.

---

## 📌 Internship Information

**Program:** AICTE Cyber Security Virtual Internship  
**Domain:** Cyber Security  
**Project Title:** Secure Data Hiding in Images Using Steganography  

---

## 📖 Project Overview

Steganography is a technique used to hide confidential information inside digital media such as images.

This project implements image-based data hiding where secret messages are embedded into image pixels and can be extracted using the decoding process.

The project focuses on understanding cybersecurity concepts, image processing, and secure data communication.

---

## ✨ Features

- Hide secret messages inside images
- Extract hidden messages from images
- Image pixel-based data embedding
- OpenCV-based image processing
- Simple Python implementation
- Demonstrates information security concepts

---

## 🛠️ Technologies Used

- Python
- OpenCV
- NumPy
- Image Steganography
- Cyber Security Concepts

---

## 📂 Project Structure

```
AICTE-Cyber-Security-Internship-Steganography

├── encryption.py
├── decryption.py
├── steganography.py
├── original_image.png
├── stego_image.png
├── AICTE_Steganography_Project_Report.pptx
├── requirements.txt
├── LICENSE
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/Indhureddie/AICTE-Cyber-Security-Internship-Steganography.git
```

Navigate to the project folder:

```bash
cd AICTE-Cyber-Security-Internship-Steganography
```

Install required dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run

### Encode / Hide Message

Run:

```bash
python encryption.py
```

### Decode / Extract Message

Run:

```bash
python decryption.py
```

---

## 🔍 Working Principle

1. User provides a secret message.
2. The message is converted into binary format.
3. Binary data is embedded into image pixels.
4. A stego image containing hidden data is generated.
5. The hidden message can be extracted using the decoding process.

---

## 📸 Output

### Original Image

```
original_image.png
```

### Stego Image

```
stego_image.png
```

---

## 📸 Demo

(Add your project screenshot here)

```
screenshots/demo.png
```

---

## 🚀 Future Enhancements

- Add AES/Fernet encryption before embedding messages
- Add password-based security
- Develop a graphical user interface
- Create a web-based application
- Improve authentication mechanisms

---

## 👩‍💻 Author

**Indhu Reddy**

GitHub:  
https://github.com/Indhureddie

---

## 📄 License

This project is licensed under the MIT License.
