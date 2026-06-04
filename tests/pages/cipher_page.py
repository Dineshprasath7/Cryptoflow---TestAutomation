from playwright.sync_api import Page

class CipherPage:
    def __init__(self, page: Page):
        self.page = page
        
        # Locators
        self.input_textarea = page.locator("#input-text")
        self.key_input = page.locator("#cipher-key")
        self.key_container = page.locator("#key-container")
        self.key_label = page.locator("#label-cipher-key")
        self.key_helper = page.locator("#key-helper")
        
        self.btn_encrypt = page.locator("#btn-encrypt")
        self.btn_decrypt = page.locator("#btn-decrypt")
        self.btn_hash = page.locator("#btn-hash")
        
        self.result_textarea = page.locator("#result-text")
        self.btn_copy = page.locator("#btn-copy")
        self.copy_status = page.locator("#copy-status")
        
        self.error_banner = page.locator("#error-banner")
        self.error_message = page.locator("#error-message")
        self.btn_close_error = page.locator("#close-error-btn")

    def navigate(self, url: str):
        """Navigates to the web app URL."""
        self.page.goto(url)

    def select_cipher(self, cipher_name: str):
        """Selects a cipher tab: 'caesar', 'vigenere', 'xor', or 'sha256'."""
        tab_id = f"#tab-{cipher_name.lower()}"
        self.page.locator(tab_id).click()

    def enter_text(self, text: str):
        """Fills the main input text area."""
        self.input_textarea.fill(text)

    def enter_key(self, key: str):
        """Fills the cipher key input field."""
        self.key_input.fill(key)

    def click_encrypt(self):
        """Clicks the Encrypt button and waits for the result (or error)."""
        self.btn_encrypt.click()
        # Wait for the spinner to disappear
        self.page.locator("#loader-encrypt").wait_for(state="hidden")

    def click_decrypt(self):
        """Clicks the Decrypt button and waits for the result (or error)."""
        self.btn_decrypt.click()
        # Wait for the spinner to disappear
        self.page.locator("#loader-decrypt").wait_for(state="hidden")

    def click_generate_hash(self):
        """Clicks the Generate Hash button and waits for the result (or error)."""
        self.btn_hash.click()
        # Wait for the spinner to disappear
        self.page.locator("#loader-hash").wait_for(state="hidden")

    def get_result(self) -> str:
        """Returns the current text in the result output area."""
        return self.result_textarea.input_value()

    def get_error_message(self) -> str:
        """Returns the text of the error banner."""
        return self.error_message.inner_text()

    def is_error_visible(self) -> bool:
        """Checks if the error banner is currently displayed."""
        return self.error_banner.is_visible()

    def close_error(self):
        """Closes the error banner by clicking the close button."""
        self.btn_close_error.click()

    def is_key_input_visible(self) -> bool:
        """Checks if the key input field container is visible."""
        return self.key_container.is_visible()

    def click_copy(self):
        """Clicks the Copy button."""
        self.btn_copy.click()

    def get_copy_status(self) -> str:
        """Returns the text of the copy button status."""
        return self.copy_status.inner_text()
