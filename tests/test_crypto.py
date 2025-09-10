"""
Unit tests for the crypto module.
"""

import unittest
import sys
import os

# Add src directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from crypto.polybius import PolybiusCipher
from crypto.vigenere import VigenereCipher

class TestPolybiusCipher(unittest.TestCase):
    """Test cases for Polybius cipher."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.cipher = PolybiusCipher()
    
    def test_encrypt_simple(self):
        """Test basic encryption."""
        plaintext = "hello"
        expected = "23 15 31 31 34"
        result = self.cipher.encrypt(plaintext)
        self.assertEqual(result, expected)
    
    def test_decrypt_simple(self):
        """Test basic decryption."""
        ciphertext = "23 15 31 31 34"
        expected = "hello"
        result = self.cipher.decrypt(ciphertext)
        self.assertEqual(result, expected)
    
    def test_encrypt_decrypt_roundtrip(self):
        """Test encryption followed by decryption."""
        plaintext = "test message"
        encrypted = self.cipher.encrypt(plaintext)
        decrypted = self.cipher.decrypt(encrypted)
        # Remove spaces for comparison since Polybius doesn't preserve them in coordinates
        expected = plaintext.replace(" ", "").replace("j", "i")
        self.assertEqual(decrypted, expected)

class TestVigenereCipher(unittest.TestCase):
    """Test cases for Vigenère cipher."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.cipher = VigenereCipher()
    
    def test_encrypt_simple(self):
        """Test basic encryption."""
        plaintext = "hello"
        key = "key"
        result = self.cipher.encrypt(plaintext, key)
        # This should produce a specific encrypted result
        self.assertNotEqual(result, plaintext)
        self.assertEqual(len(result), len(plaintext))
    
    def test_decrypt_simple(self):
        """Test basic decryption."""
        # First encrypt, then decrypt
        plaintext = "hello"
        key = "key"
        encrypted = self.cipher.encrypt(plaintext, key)
        decrypted = self.cipher.decrypt(encrypted, key)
        self.assertEqual(decrypted, plaintext)
    
    def test_encrypt_decrypt_roundtrip(self):
        """Test encryption followed by decryption with longer text."""
        plaintext = "This is a test message with spaces and punctuation!"
        key = "secretkey"
        encrypted = self.cipher.encrypt(plaintext, key)
        decrypted = self.cipher.decrypt(encrypted, key)
        self.assertEqual(decrypted, plaintext)
    
    def test_empty_key_raises_error(self):
        """Test that empty key raises ValueError."""
        with self.assertRaises(ValueError):
            self.cipher.encrypt("hello", "")
        with self.assertRaises(ValueError):
            self.cipher.decrypt("hello", "")

if __name__ == '__main__':
    unittest.main()
