import socket
from T2 import des_encrypt, des_decrypt

HOST = "0.0.0.0"  # listen semua interface
PORT = 65432

def main():
    while True:
        print("\n=== RECEIVER MENU ===")
        print("1. Encrypt (akan menampilkan plaintext dari pengirim)")
        print("2. Decrypt (akan menampilkan ciphertext dari pengirim)")
        print("3. Exit")

        choice = input("Pilih operasi (1/2/3): ").strip()
        if choice == "3":
            print("Receiver dihentikan.")
            break

        key = input("Masukkan key (8 karakter): ").strip()
        if len(key) != 8:
            print("Key harus 8 karakter.")
            continue

        print(f"\nMenunggu data pada port {PORT}...")
        receive_data(choice, key)


def receive_data(choice, key):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen(1)
        conn, addr = s.accept()
        with conn:
            print(f"Terhubung dari: {addr}")
            data = conn.recv(4096).decode('utf-8')
            if not data:
                print("Tidak ada data diterima.")
                return

            mode, recv_key, content = data.split("|", 2)

            if choice == "1":  # Encrypt
                print(f"\nPlaintext diterima: {content}")
                ciphertext = des_encrypt(content, key)
                print(f"Hasil Encrypt Ciphertext: {ciphertext}")

            elif choice == "2":  # Decrypt
                print(f"\nCiphertext diterima: {content}")
                plaintext = des_decrypt(content, key)
                print(f"Hasil Decrypt Plaintext: {plaintext}")

            else:
                print("Mode tidak dikenal.")


if __name__ == "__main__":
    main()

