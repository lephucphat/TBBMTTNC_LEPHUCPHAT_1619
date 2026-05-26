from flask import Flask, render_template, request
from cipher.caesar import CaesarCipher
from cipher.vigenere import VigenereCipher
from cipher.railfence import RailFenceCipher
from cipher.playfair import PlayFairCipher
from cipher.transposition import TranspositionCipher

app = Flask(__name__)

@app.route("/")
def home():
    return render_template('index.html')

@app.route("/caesar")
def caesar():
    return render_template('caesar.html')

@app.route("/caesar/encrypt", methods=['POST'])
def caesar_encrypt():
    text = request.form['inputPlainText']
    key = int(request.form['inputKeyPlain'])
    Caesar = CaesarCipher()
    encrypted_text = Caesar.encrypt_text(text, key)
    return render_template('caesar.html', encrypt_result=encrypted_text, plain_text=text, key_plain=str(key))

@app.route("/caesar/decrypt", methods=['POST'])
def caesar_decrypt():
    text = request.form['inputCipherText']
    key = int(request.form['inputKeyCipher'])
    Caesar = CaesarCipher()
    decrypted_text = Caesar.decrypt_text(text, key)
    return render_template('caesar.html', decrypt_result=decrypted_text, cipher_text=text, key_cipher=str(key))

@app.route("/vigenere")
def vigenere():
    return render_template('vigenere.html')

@app.route("/vigenere/encrypt", methods=['POST'])
def vigenere_encrypt():
    text = request.form['inputPlainText']
    key = request.form['inputKey']
    v = VigenereCipher()
    encrypted_text = v.vigenere_encrypt(text, key)
    return render_template('vigenere.html', encrypt_result=encrypted_text, plain_text=text, key_val=key)

@app.route("/vigenere/decrypt", methods=['POST'])
def vigenere_decrypt():
    text = request.form['inputCipherText']
    key = request.form['inputKey']
    v = VigenereCipher()
    decrypted_text = v.vigenere_decrypt(text, key)
    return render_template('vigenere.html', decrypt_result=decrypted_text, cipher_text=text, key_val=key)

@app.route("/railfence")
def railfence():
    return render_template('railfence.html')

@app.route("/railfence/encrypt", methods=['POST'])
def railfence_encrypt():
    text = request.form['inputPlainText']
    key = int(request.form['inputKey'])
    r = RailFenceCipher()
    encrypted_text = r.rail_fence_encrypt(text, key)
    return render_template('railfence.html', encrypt_result=encrypted_text, plain_text=text, key_val=str(key))

@app.route("/railfence/decrypt", methods=['POST'])
def railfence_decrypt():
    text = request.form['inputCipherText']
    key = int(request.form['inputKey'])
    r = RailFenceCipher()
    decrypted_text = r.rail_fence_decrypt(text, key)
    return render_template('railfence.html', decrypt_result=decrypted_text, cipher_text=text, key_val=str(key))

@app.route("/playfair")
def playfair():
    return render_template('playfair.html')

@app.route("/playfair/encrypt", methods=['POST'])
def playfair_encrypt():
    text = request.form['inputPlainText']
    key = request.form['inputKey']
    p = PlayFairCipher()
    matrix = p.create_playfair_matrix(key)
    encrypted_text = p.playfair_encrypt(text, matrix)
    return render_template('playfair.html', encrypt_result=encrypted_text, plain_text=text, key_val=key)

@app.route("/playfair/decrypt", methods=['POST'])
def playfair_decrypt():
    text = request.form['inputCipherText']
    key = request.form['inputKey']
    p = PlayFairCipher()
    matrix = p.create_playfair_matrix(key)
    decrypted_text = p.playfair_decrypt(text, matrix)
    return render_template('playfair.html', decrypt_result=decrypted_text, cipher_text=text, key_val=key)

@app.route("/transposition")
def transposition():
    return render_template('transposition.html')

@app.route("/transposition/encrypt", methods=['POST'])
def transposition_encrypt():
    text = request.form['inputPlainText']
    key = int(request.form['inputKey'])
    t = TranspositionCipher()
    encrypted_text = t.encrypt(text, key)
    return render_template('transposition.html', encrypt_result=encrypted_text, plain_text=text, key_val=str(key))

@app.route("/transposition/decrypt", methods=['POST'])
def transposition_decrypt():
    text = request.form['inputCipherText']
    key = int(request.form['inputKey'])
    t = TranspositionCipher()
    decrypted_text = t.decrypt(text, key)
    return render_template('transposition.html', decrypt_result=decrypted_text, cipher_text=text, key_val=str(key))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050, debug=True)