from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def main():
    return render_template('index.html')

@app.route('/getstarted', methods=['GET', 'POST'])
def index():
    encrypted_text ='Encrypted_Text' 
    decrypted_text = 'Decrypted_Text'
    if request.method == 'POST':
        if 'plaintext' in request.form:  # Encryption form was submitted
            plaintext = request.form['plaintext']
            alpha_key = request.form['alpha_key']
            polybius_square = generate_polybius_square()
            vigenere_encrypted_text = vigenere_encrypt(plaintext, alpha_key)
            encrypted_text = polybius_encrypt(vigenere_encrypted_text, polybius_square)
        elif 'ciphertext' in request.form:  # Decryption form was submitted
            ciphertext = request.form['ciphertext']
            alpha_key = request.form['alphabetic_key2']
            polybius_square = generate_polybius_square()
            polybius_decrypted_text = polybius_decrypt(ciphertext, polybius_square)
            decrypted_text = vigenere_decrypt(polybius_decrypted_text, alpha_key)
    return render_template('getstarted.html', encrypted_text=encrypted_text, decrypted_text=decrypted_text)

@app.route('/decrypt', methods=['POST'])
def decrypt():
    ciphertext = request.form['ciphertext']
    alpha_key = request.form['alphabetic_key2']

    polybius_square = generate_polybius_square()
    # Assuming Vigenère cipher is applied first and then Polybius
    polybius_decrypted_text = polybius_decrypt(ciphertext, polybius_square)
    decrypted_text = vigenere_decrypt(polybius_decrypted_text, alpha_key)

    return render_template('getstarted.html', decrypted_text=decrypted_text)

def generate_polybius_square():
    alphabet = "abcdefghiklmnopqrstuvwxyz"  
    polybius_square = [[0]*5 for _ in range(5)]
    index = 0
    for i in range(5):
        for j in range(5):
            polybius_square[i][j] = alphabet[index]
            index += 1
    return polybius_square

def polybius_encrypt(plaintext, polybius_square):
    ciphertext = ""
    for char in plaintext:
        if char == ' ':
            ciphertext += ' '
            continue
        char = char.lower()
        if char == 'j':  
            char = 'i'
        for i in range(5):
            for j in range(5):
                if char == polybius_square[i][j]:
                    ciphertext += str(i+1) + str(j+1) + ' '
    return ciphertext.strip()

def vigenere_encrypt(plaintext, key):
    ciphertext = ""
    key_index = 0
    for char in plaintext:
        if char.isalpha():
            shift = ord(key[key_index % len(key)].lower()) - ord('a')
            base = ord('a') if char.islower() else ord('A')
            ciphertext += chr((ord(char) - base + shift) % 26 + base)
            key_index += 1
        else:
            ciphertext += char
    return ciphertext


def generate_polybius_square():
    alphabet = "abcdefghiklmnopqrstuvwxyz"  # Omitting 'j' to fit 25 letters into 5x5 square
    polybius_square = [[0]*5 for _ in range(5)]
    index = 0
    for i in range(5):
        for j in range(5):
            polybius_square[i][j] = alphabet[index]
            index += 1
    return polybius_square

def polybius_decrypt(ciphertext, polybius_square):
    plaintext = ""
    coords = ciphertext.split()
    for pair in coords:
        row = int(pair[0]) - 1
        col = int(pair[1]) - 1
        plaintext += polybius_square[row][col]
    return plaintext

def vigenere_decrypt(ciphertext, key):
    plaintext = ""
    key_index = 0
    for char in ciphertext:
        if char.isalpha():
            shift = ord(key[key_index % len(key)].lower()) - ord('a')  # Convert alphabetic key to numeric shift value
            base = ord('a') if char.islower() else ord('A')
            plaintext += chr((ord(char) - base - shift) % 26 + base)
            key_index += 1
        else:
            plaintext += char
    return plaintext

if __name__ == "__main__":
    app.run(debug=True)
