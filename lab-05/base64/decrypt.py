import base64

def main():
    try:
        with open("data.txt", "r") as file:
            encoded_string = file.read().strip()

        decoded_bytes = base64.b64decode(encoded_string.encode("utf-8"))
        decoded_string = decoded_bytes.decode("utf-8")

        print("Thông tin sau khi giải mã:", decoded_string)
    except FileNotFoundError:
        print("Không tìm thấy tệp data.txt. Hãy chạy encrypt.py trước.")

if __name__ == "__main__":
    main()
