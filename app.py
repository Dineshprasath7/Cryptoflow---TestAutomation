import os
from flask import Flask, render_template, request, jsonify
from crypto_library import CaesarCipher, VigenereCipher, XorCipher, sha256_hash

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/encrypt', methods=['POST'])
def encrypt():
    data = request.get_json() or {}
    text = data.get('text', '')
    cipher = data.get('cipher', '').lower()
    key = data.get('key', '')
    
    if text is None:
        return jsonify({'error': 'Message text is required.'}), 400
        
    try:
        if cipher == 'caesar':
            try:
                shift = int(key)
            except (ValueError, TypeError):
                return jsonify({'error': 'Caesar cipher requires an integer shift key.'}), 400
            result = CaesarCipher.encrypt(text, shift)
            
        elif cipher == 'vigenere':
            if not key:
                return jsonify({'error': 'Vigenere cipher requires an alphabetic key.'}), 400
            result = VigenereCipher.encrypt(text, key)
            
        elif cipher == 'xor':
            if not key:
                return jsonify({'error': 'XOR cipher requires a key.'}), 400
            result = XorCipher.encrypt(text, key)
            
        else:
            return jsonify({'error': f'Unsupported cipher: {cipher}'}), 400
            
        return jsonify({'result': result})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/decrypt', methods=['POST'])
def decrypt():
    data = request.get_json() or {}
    text = data.get('text', '')
    cipher = data.get('cipher', '').lower()
    key = data.get('key', '')
    
    if text is None:
        return jsonify({'error': 'Ciphertext is required.'}), 400
        
    try:
        if cipher == 'caesar':
            try:
                shift = int(key)
            except (ValueError, TypeError):
                return jsonify({'error': 'Caesar cipher requires an integer shift key.'}), 400
            result = CaesarCipher.decrypt(text, shift)
            
        elif cipher == 'vigenere':
            if not key:
                return jsonify({'error': 'Vigenere cipher requires an alphabetic key.'}), 400
            result = VigenereCipher.decrypt(text, key)
            
        elif cipher == 'xor':
            if not key:
                return jsonify({'error': 'XOR cipher requires a key.'}), 400
            try:
                result = XorCipher.decrypt(text, key)
            except ValueError as ve:
                return jsonify({'error': str(ve)}), 400
            
        else:
            return jsonify({'error': f'Unsupported cipher: {cipher}'}), 400
            
        return jsonify({'result': result})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/hash', methods=['POST'])
def get_hash():
    data = request.get_json() or {}
    text = data.get('text')
    
    if text is None:
        return jsonify({'error': 'Text is required for hashing.'}), 400
        
    try:
        result = sha256_hash(text)
        return jsonify({'result': result})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Default to port 5000, can run locally or in containers
    app.run(host='127.0.0.1', port=5000, debug=True)
