import hashlib
import json
from time import time, ctime
from flask import Flask, render_template, redirect, url_for

class Blockchain:
    def __init__(self):
        self.chain = []
        self.create_genesis_block()

    def create_genesis_block(self):
        # Initial 200 Million for the Treasury
        self.create_block(proof=100, prev_hash="0"*64, txs=[{'sender':"SYSTEM", 'recipient':"TREASURY", 'amount':200000000}])

    def create_block(self, proof, prev_hash, txs):
        block = {
            'index': len(self.chain) + 1,
            'timestamp': ctime(time()),
            'transactions': txs,
            'proof': proof,
            'previous_hash': prev_hash
        }
        block_string = json.dumps(block, sort_keys=True).encode()
        block['hash'] = hashlib.sha256(block_string).hexdigest()
        self.chain.append(block)
        return block

    def proof_of_work(self, last_proof):
        proof = 0
        while True:
            guess = f'{last_proof}{proof}'.encode()
            guess_hash = hashlib.sha256(guess).hexdigest()
            if guess_hash[:4] == "0000":
                return proof
            proof += 1

# --- WEB SERVER CONFIGURATION ---
app = Flask(__name__)
apex = Blockchain()

@app.route('/')
def index():
    return render_template('index.html', 
                           length=len(apex.chain), 
                           last_hash=apex.chain[-1]['hash'])

@app.route('/mine', methods=['POST'])
def mine():
    last_block = apex.chain[-1]
    proof = apex.proof_of_work(last_block['proof'])
    
    # Reward for the manual mine
    reward_tx = [{'sender': "SYSTEM", 'recipient': "MASTER_DEV", 'amount': 50}]
    apex.create_block(proof, last_block['hash'], reward_tx)
    
    return redirect(url_for('index'))

if __name__ == "__main__":
    print("🚀 APEX GLOBAL Web Dashboard starting...")
    app.run(host='0.0.0.0', port=5000)
