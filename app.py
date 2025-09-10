"""
Flask web application for hybrid cryptography.
Combines Vigenère and Polybius ciphers for enhanced security.
"""

from flask import Flask, render_template, request
import sys
import os

# Add src directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from crypto.polybius import PolybiusCipher
from crypto.vigenere import VigenereCipher

app = Flask(__name__)

# Initialize cipher instances
polybius_cipher = PolybiusCipher()
vigenere_cipher = VigenereCipher()

@app.route('/')
def home():
    """Render the main page."""
    return render_template('index.html')

@app.route('/getstarted', methods=['GET', 'POST'])
def get_started():
    """
    Handle encryption/decryption requests.
    GET: Display the get started page
    POST: Process encryption or decryption
    """
    encrypted_text = 'Encrypted_Text'
    decrypted_text = 'Decrypted_Text'
    
    if request.method == 'POST':
        try:
            if 'plaintext' in request.form:  # Encryption form
                plaintext = request.form['plaintext']
                alpha_key = request.form['alpha_key']
                
                if not plaintext or not alpha_key:
                    encrypted_text = 'Error: Please provide both plaintext and alphabetic key'
                else:
                    # Apply Vigenère cipher first, then Polybius
                    vigenere_encrypted = vigenere_cipher.encrypt(plaintext, alpha_key)
                    encrypted_text = polybius_cipher.encrypt(vigenere_encrypted)
                    
            elif 'ciphertext' in request.form:  # Decryption form
                ciphertext = request.form['ciphertext']
                alpha_key = request.form['alphabetic_key2']
                
                if not ciphertext or not alpha_key:
                    decrypted_text = 'Error: Please provide both ciphertext and alphabetic key'
                else:
                    # Reverse the process: Polybius first, then Vigenère
                    polybius_decrypted = polybius_cipher.decrypt(ciphertext)
                    decrypted_text = vigenere_cipher.decrypt(polybius_decrypted, alpha_key)
                    
        except Exception as e:
            if 'plaintext' in request.form:
                encrypted_text = f'Error during encryption: {str(e)}'
            else:
                decrypted_text = f'Error during decryption: {str(e)}'
    
    return render_template('getstarted.html', 
                         encrypted_text=encrypted_text, 
                         decrypted_text=decrypted_text)

@app.route('/decrypt', methods=['POST'])
def decrypt():
    """
    Legacy decrypt endpoint for backward compatibility.
    Redirects to get_started with POST data.
    """
    try:
        ciphertext = request.form['ciphertext']
        alpha_key = request.form['alphabetic_key2']
        
        if not ciphertext or not alpha_key:
            decrypted_text = 'Error: Please provide both ciphertext and alphabetic key'
        else:
            # Reverse the encryption process
            polybius_decrypted = polybius_cipher.decrypt(ciphertext)
            decrypted_text = vigenere_cipher.decrypt(polybius_decrypted, alpha_key)
            
    except Exception as e:
        decrypted_text = f'Error during decryption: {str(e)}'
    
    return render_template('getstarted.html', 
                         encrypted_text='Encrypted_Text',
                         decrypted_text=decrypted_text)

if __name__ == "__main__":
    app.run(debug=True, host='127.0.0.1', port=5000)
