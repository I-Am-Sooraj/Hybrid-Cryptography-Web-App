"""
Vigenère Cipher implementation.
"""

class VigenereCipher:
    """
    Implementation of the Vigenère cipher.
    """
    
    def __init__(self):
        """Initialize the cipher."""
        pass
    
    def encrypt(self, plaintext, key):
        """
        Encrypt plaintext using Vigenère cipher.
        
        Args:
            plaintext (str): Text to encrypt
            key (str): Alphabetic key for encryption
            
        Returns:
            str: Encrypted text
        """
        if not key:
            raise ValueError("Key cannot be empty")
        
        ciphertext = ""
        key_index = 0
        key = key.lower()
        
        for char in plaintext:
            if char.isalpha():
                shift = ord(key[key_index % len(key)]) - ord('a')
                base = ord('a') if char.islower() else ord('A')
                ciphertext += chr((ord(char) - base + shift) % 26 + base)
                key_index += 1
            else:
                ciphertext += char
        return ciphertext
    
    def decrypt(self, ciphertext, key):
        """
        Decrypt ciphertext using Vigenère cipher.
        
        Args:
            ciphertext (str): Text to decrypt
            key (str): Alphabetic key for decryption
            
        Returns:
            str: Decrypted plaintext
        """
        if not key:
            raise ValueError("Key cannot be empty")
        
        plaintext = ""
        key_index = 0
        key = key.lower()
        
        for char in ciphertext:
            if char.isalpha():
                shift = ord(key[key_index % len(key)]) - ord('a')
                base = ord('a') if char.islower() else ord('A')
                plaintext += chr((ord(char) - base - shift) % 26 + base)
                key_index += 1
            else:
                plaintext += char
        return plaintext
