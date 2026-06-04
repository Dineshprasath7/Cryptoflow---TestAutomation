import pytest
from tests.pages.cipher_page import CipherPage

def test_caesar_encryption_decryption_flow(page, server_url):
    """Verifies Caesar cipher encryption and decryption loop via the Web UI."""
    cipher_page = CipherPage(page)
    cipher_page.navigate(server_url)
    
    # 1. Setup Caesar cipher variables
    original_text = "Playwright Testing is Fun!"
    shift_key = "7"
    expected_ciphertext = "Wshydypnoa Alzapun pz Mbu!" # shifted by 7
    
    # 2. Encrypt
    cipher_page.select_cipher("caesar")
    cipher_page.enter_text(original_text)
    cipher_page.enter_key(shift_key)
    cipher_page.click_encrypt()
    
    # 3. Verify ciphertext
    ciphertext = cipher_page.get_result()
    assert ciphertext == expected_ciphertext
    assert not cipher_page.is_error_visible()
    
    # 4. Decrypt back
    cipher_page.enter_text(ciphertext)
    cipher_page.click_decrypt()
    
    # 5. Verify roundtrip plaintext
    plaintext = cipher_page.get_result()
    assert plaintext == original_text
    assert not cipher_page.is_error_visible()


def test_vigenere_encryption_decryption_flow(page, server_url):
    """Verifies Vigenere cipher encryption and decryption loop via the Web UI."""
    cipher_page = CipherPage(page)
    cipher_page.navigate(server_url)
    
    # 1. Setup Vigenere variables
    original_text = "POM Architecture"
    key = "TEST"
    expected_ciphertext = "IHM Tjvmxlxmmlx" # shifted based on KEY
    
    # 2. Encrypt
    cipher_page.select_cipher("vigenere")
    cipher_page.enter_text(original_text)
    cipher_page.enter_key(key)
    cipher_page.click_encrypt()
    
    # 3. Verify ciphertext
    ciphertext = cipher_page.get_result()
    assert ciphertext == expected_ciphertext
    
    # 4. Decrypt back
    cipher_page.enter_text(ciphertext)
    cipher_page.click_decrypt()
    
    # 5. Verify roundtrip
    plaintext = cipher_page.get_result()
    assert plaintext == original_text


def test_xor_encryption_decryption_flow(page, server_url):
    """Verifies XOR encryption and decryption loop via the Web UI."""
    cipher_page = CipherPage(page)
    cipher_page.navigate(server_url)
    
    original_text = "Top Secret Message"
    key = "my_secret_key_123"
    
    # 1. Encrypt
    cipher_page.select_cipher("xor")
    cipher_page.enter_text(original_text)
    cipher_page.enter_key(key)
    cipher_page.click_encrypt()
    
    # 2. Verify hex format
    ciphertext = cipher_page.get_result()
    assert len(ciphertext) > 0
    # Ensure is valid hex representation
    int(ciphertext, 16)
    
    # 3. Decrypt back
    cipher_page.enter_text(ciphertext)
    cipher_page.click_decrypt()
    
    # 4. Verify roundtrip
    plaintext = cipher_page.get_result()
    assert plaintext == original_text


def test_sha256_hash_flow(page, server_url):
    """Verifies SHA-256 hashing. Ensures Key input and Decrypt buttons are hidden/unused."""
    cipher_page = CipherPage(page)
    cipher_page.navigate(server_url)
    
    # 1. Select SHA-256 tab
    cipher_page.select_cipher("sha256")
    
    # 2. Verify Key Input is HIDDEN and Generate Hash is VISIBLE
    assert not cipher_page.is_key_input_visible()
    assert cipher_page.btn_hash.is_visible()
    assert not cipher_page.btn_encrypt.is_visible()
    assert not cipher_page.btn_decrypt.is_visible()
    
    # 3. Compute hash
    text_to_hash = "jenkins-pipeline-project"
    expected_hash = "65715efbf7c2decfce26fa32d43d3b768c6e2ca9cb4187f54de20d8291079d39"
    
    cipher_page.enter_text(text_to_hash)
    cipher_page.click_generate_hash()
    
    # 4. Verify output
    result_hash = cipher_page.get_result()
    assert result_hash == expected_hash


def test_form_validation_and_errors(page, server_url):
    """Verifies client-side validation errors and backend error propagation."""
    cipher_page = CipherPage(page)
    cipher_page.navigate(server_url)
    
    # --- Case 1: Empty text error ---
    cipher_page.select_cipher("caesar")
    cipher_page.enter_text("")
    cipher_page.enter_key("3")
    cipher_page.click_encrypt()
    
    assert cipher_page.is_error_visible()
    assert "enter some text" in cipher_page.get_error_message().lower()
    
    # Close error banner
    cipher_page.close_error()
    assert not cipher_page.is_error_visible()
    
    # --- Case 2: Empty Key error ---
    cipher_page.enter_text("Some text")
    cipher_page.enter_key("")
    cipher_page.click_encrypt()
    
    assert cipher_page.is_error_visible()
    assert "key is required" in cipher_page.get_error_message().lower()
    
    cipher_page.close_error()
    
    # --- Case 3: Caesar non-integer key error ---
    cipher_page.enter_text("Some text")
    cipher_page.enter_key("not-a-number")
    cipher_page.click_encrypt()
    
    assert cipher_page.is_error_visible()
    assert "must be a valid integer" in cipher_page.get_error_message().lower()
    
    cipher_page.close_error()

    # --- Case 4: XOR decrypt invalid hex (propagated backend error) ---
    cipher_page.select_cipher("xor")
    cipher_page.enter_text("non-hex-characters-here")
    cipher_page.enter_key("secret")
    cipher_page.click_decrypt()
    
    assert cipher_page.is_error_visible()
    assert "invalid hex format" in cipher_page.get_error_message().lower()
