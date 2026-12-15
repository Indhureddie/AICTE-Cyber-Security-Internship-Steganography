import cv2
import os
import numpy as np


def encode_message(img, msg, password):
    msg = password + "|" + msg + "#####"

    binary_msg = ''.join(format(ord(i), '08b') for i in msg)

    if len(binary_msg) > img.size:
        raise ValueError("Message is too long for the image.")

    data_index = 0

    for row in img:
        for pixel in row:
            for i in range(3):  # R, G, B channels
                if data_index < len(binary_msg):
                    pixel[i] = (pixel[i] & ~1) | int(binary_msg[data_index])
                    data_index += 1
                else:
                    break

    cv2.imwrite("stego_image.png", img)

    print("Message encoded successfully.")
    os.system("start stego_image.png")


def decode_message(img, password):

    binary_msg = ""

    for row in img:
        for pixel in row:
            for i in range(3):
                binary_msg += str(pixel[i] & 1)

    chars = [
        binary_msg[i:i+8]
        for i in range(0, len(binary_msg), 8)
    ]

    decoded_msg = ''.join(
        chr(int(char, 2))
        for char in chars
        if len(char) == 8
    )

    extracted_data = decoded_msg.split("#####")[0]

    if "|" not in extracted_data:
        print("No hidden message found.")
        return

    stored_password, message = extracted_data.split("|", 1)

    if stored_password == password:
        print("Decrypted message:", message)
    else:
        print("Incorrect password. Access denied.")


if __name__ == "__main__":

    img = cv2.imread("original_image.png")

    if img is None:
        raise FileNotFoundError(
            "original_image.png not found."
        )

    msg = input("Enter secret message: ")
    password = input("Enter a passcode: ")

    encode_message(img, msg, password)

    img = cv2.imread("stego_image.png")

    if img is None:
        raise FileNotFoundError(
            "stego_image.png not found."
        )

    pas = input("Enter passcode for decryption: ")

    decode_message(img, pas)
