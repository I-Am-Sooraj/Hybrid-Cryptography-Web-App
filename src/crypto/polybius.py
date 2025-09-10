"""
Polybius Square Cipher implementation.
"""

class PolybiusCipher:
    """
    Implementation of the Polybius Square cipher.
    """
    
    def __init__(self):
        """Initialize the cipher with a standard 5x5 grid."""
        self.alphabet = "abcdefghiklmnopqrstuvwxyz"  # Omitting 'j' to fit 25 letters
        self.square = self._generate_square()
    
    def _generate_square(self):
        """Generate a 5x5 Polybius square."""
        square = [['' for _ in range(5)] for _ in range(5)]
        index = 0
        for i in range(5):
            for j in range(5):
                square[i][j] = self.alphabet[index]
                index += 1
        return square
    
    def encrypt(self, plaintext):
        """
        Encrypt plaintext using Polybius square.
        
        Args:
            plaintext (str): Text to encrypt
            
        Returns:
            str: Encrypted text with coordinate pairs
        """
        ciphertext = ""
        for char in plaintext:
            if char == ' ':
                ciphertext += ' '
                continue
            char = char.lower()
            if char == 'j':  # Convert 'j' to 'i'
                char = 'i'
            
            # Find character in square
            for i in range(5):
                for j in range(5):
                    if char == self.square[i][j]:
                        ciphertext += str(i+1) + str(j+1) + ' '
                        break
        return ciphertext.strip()
    
    def decrypt(self, ciphertext):
        """
        Decrypt ciphertext using Polybius square.
        
        Args:
            ciphertext (str): Text to decrypt (coordinate pairs)
            
        Returns:
            str: Decrypted plaintext
        """
        plaintext = ""
        coords = ciphertext.split()
        for pair in coords:
            if len(pair) == 2:
                row = int(pair[0]) - 1
                col = int(pair[1]) - 1
                plaintext += self.square[row][col]
        return plaintext
