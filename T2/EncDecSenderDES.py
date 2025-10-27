import socket
from T2 import des_encrypt, des_decrypt

HOST = input("Masukkan IP Receiver: ").strip()
PORT = 65432  # pastikan sama dengan di receiver

def main():
    while True:
        print("\n=== SENDER MENU ===")
        print("1. Encrypt & Kirim Ciphertext")
        print("2. Decrypt & Kirim Plaintext")
        print("3. Exit")

        choice = input("Pilih operasi (1/2/3): ").strip()
        if choice == "3":
            print("Program dihentikan.")
            break

        key = input("Masukkan key (8 karakter): ").strip()
        if len(key) != 8:
            print("Key harus 8 karakter.")
            continue

        if choice == "1":  # ENCRYPT
            plaintext = input("Masukkan plaintext: ")
            ciphertext = des_encrypt(plaintext, key)
            print(f"\nCiphertext yang dikirim: {ciphertext}")
            mode = "ENCRYPT"

            send_to_receiver(mode, key, ciphertext)

        elif choice == "2":  # DECRYPT
            ciphertext = input("Masukkan ciphertext (hex): ")
            plaintext = des_decrypt(ciphertext, key)
            print(f"\nPlaintext yang dikirim: {plaintext}")
            mode = "DECRYPT"

            send_to_receiver(mode, key, plaintext)

        else:
            print("Pilihan tidak valid.")


def send_to_receiver(mode, key, data):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((HOST, PORT))
            payload = f"{mode}|{key}|{data}"
            s.sendall(payload.encode('utf-8'))
            print("\nData berhasil dikirim ke receiver.")
    except Exception as e:
        print("Gagal mengirim data:", e)


if __name__ == "__main__":
    main()

