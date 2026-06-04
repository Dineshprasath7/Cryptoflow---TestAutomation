import hashlib
import base64

class CaesarCipher:
    @staticmethod
    def encrypt(text: str, shift: int) -> str:
        """Encrypts text using Caesar Cipher with a given shift."""
        result = []
        for char in text:
            if char.isalpha():
                # Determine ASCII offset based on case
                start = ord('A') if char.isupper() else ord('a')
                # Shift and wrap around the 26 letters of alphabet
                new_char = chr(start + (ord(char) - start + shift) % 26)
                result.append(new_char)
            else:
                result.append(char)
        return "".join(result)

    @staticmethod
    def decrypt(text: str, shift: int) -> str:
        """Decrypts text using Caesar Cipher with a given shift."""
        return CaesarCipher.encrypt(text, -shift)


class VigenereCipher:
    @staticmethod
    def _get_shift_amounts(key: str) -> list[int]:
        """Converts key string to a list of shifts (0-25)."""
        shifts = []
        for char in key:
            if char.isalpha():
                start = ord('A') if char.isupper() else ord('a')
                shifts.append((ord(char) - start) % 26)
        return shifts

    @classmethod
    def encrypt(cls, text: str, key: str) -> str:
        """Encrypts text using Vigenere Cipher with a given key."""
        if not key:
            return text
        shifts = cls._get_shift_amounts(key)
        if not shifts:
            return text
        
        result = []
        key_index = 0
        for char in text:
            if char.isalpha():
                start = ord('A') if char.isupper() else ord('a')
                shift = shifts[key_index % len(shifts)]
                new_char = chr(start + (ord(char) - start + shift) % 26)
                result.append(new_char)
                key_index += 1
            else:
                result.append(char)
        return "".join(result)

    @classmethod
    def decrypt(cls, text: str, key: str) -> str:
        """Decrypts text using Vigenere Cipher with a given key."""
        if not key:
            return text
        shifts = cls._get_shift_amounts(key)
        if not shifts:
            return text
        
        result = []
        key_index = 0
        for char in text:
            if char.isalpha():
                start = ord('A') if char.isupper() else ord('a')
                shift = shifts[key_index % len(shifts)]
                new_char = chr(start + (ord(char) - start - shift) % 26)
                result.append(new_char)
                key_index += 1
            else:
                result.append(char)
        return "".join(result)


class XorCipher:
    @staticmethod
    def encrypt(text: str, key: str) -> str:
        """Encrypts text using XOR with a given key, outputting hex representation."""
        if not key:
            raise ValueError("XOR Key cannot be empty.")
        
        key_bytes = key.encode('utf-8')
        text_bytes = text.encode('utf-8')
        
        encrypted_bytes = bytearray()
        for i, byte in enumerate(text_bytes):
            key_byte = key_bytes[i % len(key_bytes)]
            encrypted_bytes.append(byte ^ key_byte)
            
        return encrypted_bytes.hex()

    @staticmethod
    def decrypt(hex_text: str, key: str) -> str:
        """Decrypts a hex representation of XOR-encrypted text using a given key."""
        if not key:
            raise ValueError("XOR Key cannot be empty.")
        
        try:
            encrypted_bytes = bytes.fromhex(hex_text)
        except ValueError:
            raise ValueError("Invalid hex format for decryption.")
            
        key_bytes = key.encode('utf-8')
        
        decrypted_bytes = bytearray()
        for i, byte in enumerate(encrypted_bytes):
            key_byte = key_bytes[i % len(key_bytes)]
            decrypted_bytes.append(byte ^ key_byte)
            
        try:
            return decrypted_bytes.decode('utf-8')
        except UnicodeDecodeError:
            raise ValueError("Decrypted payload is not valid UTF-8. Ensure key and input are correct.")


def sha256_hash(text: str) -> str:
    """Computes the SHA-256 hash of a string."""
    return hashlib.sha256(text.encode('utf-8')).hexdigest()
