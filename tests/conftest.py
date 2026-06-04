import subprocess
import time
import socket
import pytest

def is_server_listening(host="127.0.0.1", port=5000):
    """Helper to check if a TCP port is open and listening."""
    try:
        with socket.create_connection((host, port), timeout=0.5):
            return True
    except OSError:
        return False

@pytest.fixture(scope="session")
def server_url():
    """Starts the Flask web application in a background subprocess for the duration of the test session."""
    # Start the Flask app.py server
    process = subprocess.Popen(
        ["python", "app.py"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    
    # Wait for the server to spin up and start listening on port 5000
    timeout = 10.0
    start_time = time.time()
    server_ready = False
    
    while time.time() - start_time < timeout:
        if is_server_listening("127.0.0.1", 5000):
            server_ready = True
            break
        # Check if the process exited prematurely
        if process.poll() is not None:
            stdout, stderr = process.communicate()
            raise RuntimeError(f"Flask process exited with code {process.returncode}. Stderr: {stderr}")
        time.sleep(0.2)
        
    if not server_ready:
        process.terminate()
        process.wait()
        raise RuntimeError("Timed out waiting for Flask server to start on port 5000.")
        
    # Yield the base URL for tests to use
    yield "http://127.0.0.1:5000"
    
    # Terminate the Flask server cleanly on teardown
    process.terminate()
    try:
        process.wait(timeout=3)
    except subprocess.TimeoutExpired:
        process.kill()
        process.wait()
