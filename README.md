# SecureShare - Hybrid Cryptography Web App

![SecureShare](static/images/Secure%20Share%20Logo.png)

A web application that implements hybrid cryptography using a combination of Vigenère and Polybius ciphers for enhanced text encryption and decryption.

## Features

- **🔐 Secure Encryption**: Combines Vigenère and Polybius ciphers for robust security
- **🔑 Key Management**: Effective key management for both cipher algorithms
- **⚙️ Customizable Parameters**: Flexible encryption parameters including custom keys
- **🌐 Web Interface**: User-friendly web interface built with Flask
- **🎨 Modern Design**: Responsive design with clean, professional styling

## Algorithm Overview

SecureShare uses a two-layer encryption approach:

1. **Vigenère Cipher**: A polyalphabetic substitution cipher that uses a keyword to encrypt the plaintext
2. **Polybius Square**: A substitution cipher that replaces each letter with its coordinates in a 5×5 grid

### Encryption Process
```
Plaintext → Vigenère Encryption → Polybius Encryption → Ciphertext
```

### Decryption Process
```
Ciphertext → Polybius Decryption → Vigenère Decryption → Plaintext
```

## Project Structure

```
Hybrid-Cryptography-Web-App/
├── src/
│   └── crypto/
│       ├── __init__.py          # Crypto module initialization
│       ├── polybius.py          # Polybius cipher implementation
│       └── vigenere.py          # Vigenère cipher implementation
├── static/
│   ├── styles.css               # Application styles
│   └── images/                  # Static images
├── templates/
│   ├── index.html               # Home page template
│   └── getstarted.html          # Encryption/decryption page
├── tests/                       # Unit tests (future implementation)
├── app.py                       # Flask application main file
├── requirements.txt             # Python dependencies
├── .gitignore                   # Git ignore rules
├── LICENSE                      # MIT License
└── README.md                    # Project documentation
```

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/I-Am-Sooraj/Hybrid-Cryptography-Web-App.git
   cd Hybrid-Cryptography-Web-App
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the application**
   Open your web browser and navigate to `http://127.0.0.1:5000`

## Usage

### Encryption
1. Navigate to the "Get Started" page
2. Enter your plaintext in the encryption section
3. Provide an alphabetic key (letters only)
4. Click "Encrypt" to get the encrypted result

### Decryption
1. In the decryption section, enter the ciphertext (coordinate pairs)
2. Enter the same alphabetic key used for encryption
3. Click "Decrypt" to retrieve the original message

### Example
- **Plaintext**: `HELLO WORLD`
- **Key**: `SECRET`
- **After Vigenère**: `ZINCS OSGNH`
- **After Polybius**: `55 24 33 13 43 34 43 22 33 25`

## API Endpoints

- `GET /` - Home page
- `GET /getstarted` - Encryption/decryption interface
- `POST /getstarted` - Process encryption/decryption requests
- `POST /decrypt` - Legacy decryption endpoint

## Technical Details

### Vigenère Cipher
- **Type**: Polyalphabetic substitution cipher
- **Key**: Alphabetic string (repeats as needed)
- **Character Set**: Preserves case and non-alphabetic characters

### Polybius Square
- **Grid Size**: 5×5 (25 letters, J mapped to I)
- **Output Format**: Coordinate pairs (row-column)
- **Alphabet**: `ABCDEFGHIKLMNOPQRSTUVWXYZ`

## Security Considerations

⚠️ **Educational Purpose**: This application is designed for educational purposes and demonstrates classical cryptographic techniques. It should not be used for securing sensitive information in production environments.

**Limitations:**
- Classical ciphers are vulnerable to frequency analysis
- No key exchange mechanism implemented
- Not suitable for modern cryptographic requirements

## Development Team

| Name                   | Role               | Student ID |
|------------------------|--------------------|------------|
| **Rajvardhan Thakur**  | Project Manager    | 121AX044   |
| **Sakshi Kadam**       | Backend Developer  | 121AX049   |
| **Sooraj Subramanian** | Frontend Developer | 121AX054   |

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add some feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Create a new Pull Request

## Testing

To run tests (when implemented):
```bash
python -m pytest tests/
```

## Dependencies

- **Flask 2.3.3**: Web framework
- **Werkzeug 2.3.7**: WSGI web application library

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Classical cryptography principles and implementations
- Flask web framework documentation
- Educational resources on hybrid cryptography

---

**⚡ Quick Start**: `python app.py` and visit `http://127.0.0.1:5000` to get started!
