import os

def encode():
    in_img = input("Enter cover image filename: ").strip()
    secret_file = input("Enter secret file to hide: ").strip()
    out_img = input("Enter output image filename: ").strip()

    if not os.path.exists(in_img):
        print("[-] Cover image not found.")
        return
    if not os.path.exists(secret_file):
        print("[-] Secret file not found.")
        return

    with open(in_img, "rb") as f:
        img_data = bytearray(f.read())
    with open(secret_file, "rb") as f:
        secret_data = f.read()

    marker = b"STEGO"
    length = len(secret_data).to_bytes(4, "big")
    payload = marker + length + secret_data

    img_data.extend(payload)

    with open(out_img, "wb") as f:
        f.write(img_data)
    print(f"[+] Secret hidden in {out_img}")


def decode():
    stego_img = input("Enter stego image filename: ").strip()
    out_file = input("Enter output filename for extracted secret: ").strip()

    if not os.path.exists(stego_img):
        print("[-] Stego image not found.")
        return

    with open(stego_img, "rb") as f:
        data = f.read()

    marker_index = data.find(b"STEGO")
    if marker_index == -1:
        print("[-] No hidden data found.")
        return

    length = int.from_bytes(data[marker_index+5:marker_index+9], "big")
    secret_data = data[marker_index+9:marker_index+9+length]

    with open(out_file, "wb") as f:
        f.write(secret_data)
    print(f"[+] Secret extracted to {out_file}")


def main():
    print("===== Steganography Tool =====")
    print("1) Encode (Hide a file in image)")
    print("2) Decode (Extract hidden file)")
    choice = input("Choose option [1/2]: ").strip()

    if choice == "1":
        encode()
    elif choice == "2":
        decode()
    else:
        print("[-] Invalid choice.")


if __name__ == "__main__":
    main()
