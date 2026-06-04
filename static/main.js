document.addEventListener('DOMContentLoaded', () => {
    // DOM Elements
    const tabButtons = document.querySelectorAll('.tab-btn');
    const errorBanner = document.getElementById('error-banner');
    const errorMessage = document.getElementById('error-message');
    const closeErrorBtn = document.getElementById('close-error-btn');
    
    const inputText = document.getElementById('input-text');
    const keyContainer = document.getElementById('key-container');
    const labelCipherKey = document.getElementById('label-cipher-key');
    const keyHelper = document.getElementById('key-helper');
    const cipherKey = document.getElementById('cipher-key');
    
    const btnEncrypt = document.getElementById('btn-encrypt');
    const btnDecrypt = document.getElementById('btn-decrypt');
    const btnHash = document.getElementById('btn-hash');
    
    const textEncrypt = document.getElementById('text-encrypt');
    const textDecrypt = document.getElementById('text-decrypt');
    const textHash = document.getElementById('text-hash');
    
    const loaderEncrypt = document.getElementById('loader-encrypt');
    const loaderDecrypt = document.getElementById('loader-decrypt');
    const loaderHash = document.getElementById('loader-hash');
    
    const resultText = document.getElementById('result-text');
    const btnCopy = document.getElementById('btn-copy');
    const copyStatus = document.getElementById('copy-status');

    // Current active cipher state
    let activeCipher = 'caesar';

    // Tab configuration
    const cipherConfigs = {
        caesar: {
            keyLabel: 'Shift Key',
            keyHelper: 'Shift value must be a number',
            keyPlaceholder: 'e.g., 3',
            showKey: true,
            actions: 'cipher'
        },
        vigenere: {
            keyLabel: 'Vigenère Key',
            keyHelper: 'Alphabetic key string',
            keyPlaceholder: 'e.g., key',
            showKey: true,
            actions: 'cipher'
        },
        xor: {
            keyLabel: 'XOR Key',
            keyHelper: 'Secret key string',
            keyPlaceholder: 'e.g., mysecretkey',
            showKey: true,
            actions: 'cipher'
        },
        sha256: {
            showKey: false,
            actions: 'hash'
        }
    };

    // Tab Switch Logic
    tabButtons.forEach(button => {
        button.addEventListener('click', () => {
            // Remove active class from all tabs
            tabButtons.forEach(btn => btn.classList.remove('active'));
            // Add active class to clicked tab
            button.classList.add('active');
            
            // Set current state
            activeCipher = button.dataset.cipher;
            const config = cipherConfigs[activeCipher];
            
            // Update Form UI based on config
            if (config.showKey) {
                keyContainer.classList.remove('hidden');
                labelCipherKey.textContent = config.keyLabel;
                keyHelper.textContent = config.keyHelper;
                cipherKey.placeholder = config.keyPlaceholder;
                cipherKey.required = true;
            } else {
                keyContainer.classList.add('hidden');
                cipherKey.required = false;
            }
            
            // Update buttons display
            if (config.actions === 'cipher') {
                btnEncrypt.classList.remove('hidden');
                btnDecrypt.classList.remove('hidden');
                btnHash.classList.add('hidden');
            } else {
                btnEncrypt.classList.add('hidden');
                btnDecrypt.classList.add('hidden');
                btnHash.classList.remove('hidden');
            }
            
            // Clear current inputs/outputs/errors
            hideError();
            resultText.value = '';
        });
    });

    // Helper functions for displaying errors
    function showError(msg) {
        errorMessage.textContent = msg;
        errorBanner.classList.add('show');
        errorBanner.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    function hideError() {
        errorBanner.classList.remove('show');
    }

    closeErrorBtn.addEventListener('click', hideError);

    // Loader controls
    function setSubmitting(btnType, isSubmitting) {
        let loader, textEl, label;
        if (btnType === 'encrypt') {
            loader = loaderEncrypt;
            textEl = textEncrypt;
            label = 'Encrypt';
        } else if (btnType === 'decrypt') {
            loader = loaderDecrypt;
            textEl = textDecrypt;
            label = 'Decrypt';
        } else {
            loader = loaderHash;
            textEl = textHash;
            label = 'Generate Hash';
        }

        if (isSubmitting) {
            loader.style.display = 'inline-block';
            textEl.textContent = 'Processing...';
            btnEncrypt.disabled = true;
            btnDecrypt.disabled = true;
            btnHash.disabled = true;
        } else {
            loader.style.display = 'none';
            textEl.textContent = label;
            btnEncrypt.disabled = false;
            btnDecrypt.disabled = false;
            btnHash.disabled = false;
        }
    }

    // Client-side Input Validation
    function validateInputs(action) {
        hideError();
        
        // 1. Text check
        const textValue = inputText.value.trim();
        if (!textValue) {
            showError('Please enter some text in the Input Text area.');
            return false;
        }

        // 2. Key check (if cipher requires key)
        const config = cipherConfigs[activeCipher];
        if (config.showKey) {
            const keyValue = cipherKey.value.trim();
            if (!keyValue) {
                showError(`A key is required for the ${activeCipher} cipher.`);
                return false;
            }

            if (activeCipher === 'caesar') {
                const parsed = parseInt(keyValue, 10);
                if (isNaN(parsed)) {
                    showError('Caesar Cipher key must be a valid integer.');
                    return false;
                }
            }
        }
        
        return true;
    }

    // Perform API Request
    async function performAction(action) {
        if (!validateInputs(action)) return;

        const text = inputText.value;
        const key = cipherKey.value;
        
        // Set loading state
        setSubmitting(action, true);
        
        let url = `/api/${action}`;
        let bodyData = { text };
        
        if (action !== 'hash') {
            bodyData.cipher = activeCipher;
            bodyData.key = key;
        }

        try {
            const response = await fetch(url, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(bodyData)
            });

            const data = await response.get_json ? await response.get_json() : await response.json();

            if (!response.ok) {
                showError(data.error || 'Server error. Please try again.');
                resultText.value = '';
            } else {
                resultText.value = data.result;
            }
        } catch (err) {
            showError('Network error. Ensure the server is running and try again.');
            resultText.value = '';
        } finally {
            setSubmitting(action, false);
        }
    }

    // Event Listeners for Actions
    btnEncrypt.addEventListener('click', () => performAction('encrypt'));
    btnDecrypt.addEventListener('click', () => performAction('decrypt'));
    btnHash.addEventListener('click', () => performAction('hash'));

    // Copy to Clipboard
    btnCopy.addEventListener('click', async () => {
        if (!resultText.value) return;

        try {
            await navigator.clipboard.writeText(resultText.value);
            btnCopy.classList.add('copied');
            copyStatus.textContent = 'Copied!';
            
            setTimeout(() => {
                btnCopy.classList.remove('copied');
                copyStatus.textContent = 'Copy';
            }, 2000);
        } catch (err) {
            showError('Failed to copy to clipboard.');
        }
    });
});
