import pytest
from crypto_library import CaesarCipher, VigenereCipher, XorCipher, sha256_hash

def test_caesar_cipher_basic():
    # Test encryption
    assert CaesarCipher.encrypt("ABC", 3) == "DEF"
    assert CaesarCipher.encrypt("abc", 3) == "def"
    
    # Test wrapping around alphabet
    assert CaesarCipher.encrypt("XYZ", 3) == "ABC"
    assert CaesarCipher.encrypt("xyz", 3) == "abc"
    
    # Test preserving non-alphabetic chars
    assert CaesarCipher.encrypt("Hello, World! 123", 5) == "Mjqqt, Btwqi! 123"
    
    # Test large shifts
    assert CaesarCipher.encrypt("abc", 29) == "def"  # 29 % 26 = 3

def test_caesar_cipher_decryption():
    # Test basic decryption
    assert CaesarCipher.decrypt("DEF", 3) == "ABC"
    assert CaesarCipher.decrypt("def", 3) == "abc"
    
    # Test wrapping
    assert CaesarCipher.decrypt("ABC", 3) == "XYZ"
    assert CaesarCipher.decrypt("abc", 3) == "xyz"
    
    # Round-trip check
    original = "The Quick Brown Fox Jumps Over 13 Lazy Dogs!"
    encrypted = CaesarCipher.encrypt(original, 13)
    decrypted = CaesarCipher.decrypt(encrypted, 13)
    assert decrypted == original


def test_vigenere_cipher_basic():
    # Test basic encryption
    assert VigenereCipher.encrypt("ATTACKATDAWN", "LEMON") == "LXFOPVEOFNHR"
    
    # Test basic decryption
    assert VigenereCipher.decrypt("LXFOPVEOFNHR", "LEMON") == "ATTACKATDAWN"
    
    # Test with case preservation and non-alphabetic characters
    original = "Hello, World!"
    key = "KEY"
    encrypted = VigenereCipher.encrypt(original, key)
    assert encrypted == "Rijvs, Uyvld!"
    assert VigenereCipher.decrypt(encrypted, key) == original


def test_xor_cipher():
    # Test encryption outputs a hex string
    text = "Hello World"
    key = "secret_key"
    
    encrypted_hex = XorCipher.encrypt(text, key)
    assert isinstance(encrypted_hex, str)
    # Ensure it's valid hex
    int(encrypted_hex, 16)
    
    # Test decryption
    decrypted = XorCipher.decrypt(encrypted_hex, key)
    assert decrypted == text

def test_xor_cipher_errors():
    # Empty key error
    with pytest.raises(ValueError, match="XOR Key cannot be empty"):
        XorCipher.encrypt("hello", "")
        
    with pytest.raises(ValueError, match="XOR Key cannot be empty"):
        XorCipher.decrypt("abcdef", "")
        
    # Invalid hex decryption error
    with pytest.raises(ValueError, match="Invalid hex format"):
        XorCipher.decrypt("non-hex-string", "key")


def test_sha256_hash():
    text = "hello"
    # Known SHA-256 hash for "hello"
    expected = "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"
    assert sha256_hash(text) == expected
    
    # Different inputs yield different hashes
    assert sha256_hash("hello") != sha256_hash("world")
