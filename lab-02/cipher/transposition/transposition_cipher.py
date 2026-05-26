class TranspositionCipher:
    def __init__(self):
        pass

    def encrypt(self, text, key):
        encrypted_text = ''
        for col in range(key):
            pointer = col
            while pointer < len(text):
                encrypted_text += text[pointer]
                pointer += key
        return encrypted_text

    def decrypt(self, text, key):
        num_cols = key
        num_rows = len(text) // key
        num_extra = len(text) % key
        decrypted_text = [''] * num_cols
        col = 0
        idx = 0
        for col in range(num_cols):
            col_len = num_rows + (1 if col < num_extra else 0)
            decrypted_text[col] = text[idx:idx + col_len]
            idx += col_len
        result = ''
        for row in range(num_rows + (1 if num_extra else 0)):
            for col in range(num_cols):
                if row < len(decrypted_text[col]):
                    result += decrypted_text[col][row]
        return result