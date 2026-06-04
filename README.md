# Cryptographic Playground & Automated Testing Framework (Playwright + Python)

This project contains:
1. **A Custom Cryptographic Library**: Supports Caesar Cipher, Vigenère Cipher, XOR Cipher, and SHA-256 Hashing.
2. **A Premium Flask Web App**: A responsive single-page web app styled with glassmorphism and a dark-theme aesthetic, showcasing the ciphers.
3. **Automated Testing Suite**:
   - **Unit Tests**: Coverage for library ciphers (`tests/test_crypto_lib.py`).
   - **Playwright Integration Tests**: End-to-end browser tests using the Page Object Model (POM) architecture (`tests/test_web_ui.py`).
4. **Jenkins Pipeline (`Jenkinsfile`)**: A Declarative Pipeline to run unit tests, UI integration tests, and output HTML results and pass/fail analytics.

---

## Project Structure

```
├── crypto_library/
│   ├── __init__.py
│   └── ciphers.py          # Core cryptographic algorithms
├── static/
│   ├── main.js             # Form actions, tab toggles, and REST API calls
│   └── style.css           # Modern dark-mode glassmorphic design system
├── templates/
│   └── index.html          # UI markup
├── tests/
│   ├── pages/
│   │   ├── __init__.py
│   │   └── cipher_page.py  # Page Object Model (POM) pattern for Web UI
│   ├── __init__.py
│   ├── conftest.py         # Pytest fixtures (spins up Flask server in background)
│   ├── test_crypto_lib.py  # Unit tests for the cipher algorithms
│   └── test_web_ui.py      # Playwright web automation integration tests
├── app.py                  # Flask web server
├── Jenkinsfile             # Jenkins CI Declarative Pipeline configuration
├── requirements.txt        # Project dependencies
└── README.md               # Setup and usage guide (this file)
```

---

## Local Setup & Installation

### Prerequisites
- Python 3.10+
- Browser dependencies for Playwright

### 1. Create a Virtual Environment and Install Dependencies
Open your terminal (PowerShell, Bash, or cmd) and run:
```bash
# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

# Install required Python packages
pip install -r requirements.txt
```

### 2. Install Playwright Browsers
Install the headless browser binaries required for Playwright:
```bash
playwright install chromium
```

---

## Running the Application Locally

Start the Flask development server:
```bash
python app.py
```
Open your browser and navigate to: **[http://127.0.0.1:5000](http://127.0.0.1:5000)** to interact with the Cryptographic Playground interface.

---

## Running Tests

Ensure your virtual environment is active before running tests.

### 1. Run Unit Tests Only
Executes fast module-level tests for the algorithms:
```bash
pytest tests/test_crypto_lib.py
```

### 2. Run Playwright UI Integration Tests
This command automatically starts the Flask app in the background, runs headless browser actions via Playwright (exercising Caesar, Vigenère, XOR, SHA-256, and input validations), and terminates the server on completion:
```bash
pytest tests/test_web_ui.py
```

### 3. Run All Tests and Generate HTML Reports
Generates visual pass/fail analytics reports:
```bash
pytest --html=reports/playwright-report.html --self-contained-html --junitxml=reports/results.xml
```
*The HTML test execution report will be saved inside `reports/playwright-report.html`.*

---

## Jenkins CI/CD Setup

1. **Install Jenkins Plugins**:
   - Ensure the **Pipeline** plugin, **JUnit** plugin, and **HTML Publisher** plugin are installed in your Jenkins instance.
2. **Create a Pipeline Job**:
   - In Jenkins, click **New Item**, select **Pipeline**, and name it `crypto-playground-pipeline`.
3. **Configure Pipeline Script**:
   - Under **Pipeline Definition**, select **Pipeline script from SCM**.
   - Select **Git** and input your repository URL.
   - Set the script path to `Jenkinsfile`.
4. **Run the Build**:
   - Click **Build Now**. The pipeline will automatically execute checkout, install Python packages, pull Chromium binaries, run unit/UI tests, publish XML test metrics, and archive the HTML reports.
