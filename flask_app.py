from flask import Flask, render_template, redirect, url_for
from network import Blockchain

app = Flask(__name__)
blockchain = Blockchain()

# Empire Economics Data
TOKEN_INFO = {
    "name": "APEX Token",
    "symbol": "APX",
    "total_supply": "1,000,000,000",
    "circulating_supply": "250,000,000",
    "launch_price": "$0.01",
    "current_status": "Surging"
}

@app.route('/')
def home():
    return render_template('index.html',
                           length=len(blockchain.chain),
                           last_hash=blockchain.chain[-1]['hash'])

@app.route('/ledger')
def display_ledger():
    return render_template('blockchain.html', chain=blockchain.chain)

@app.route('/tokenomics')
def tokenomics():
    return render_template('tokenomics.html', info=TOKEN_INFO)

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/mine_block', methods=['GET', 'POST'])
def mine_block():
    previous_block = blockchain.chain[-1]
    proof = blockchain.proof_of_work(previous_block['proof'])
    reward_tx = [{'sender': 'SYSTEM', 'recipient': 'MASTER_DEV', 'amount': 50}]
    blockchain.create_block(proof, previous_block['hash'], reward_tx)
    return redirect(url_for('display_ledger'))

if __name__ == '__main__':
    print("🚀 APEX GLOBAL Full Web App starting...")
    app.run(host='0.0.0.0', port=5000)
