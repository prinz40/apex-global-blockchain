from flask import Flask, render_template, redirect, url_for
from blockchain import Blockchain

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
    return render_template('index.html')

@app.route('/ledger')
def display_ledger():
    return render_template('blockchain.html', chain=blockchain.chain)

@app.route('/tokenomics')
def tokenomics():
    # This renders the new Tokenomics/Wealth page
    return render_template('tokenomics.html', info=TOKEN_INFO)

@app.route('/mine_block')
def mine_block():
    previous_block = blockchain.get_previous_block()
    previous_proof = previous_block['proof']
    proof = previous_proof + 1
    previous_hash = blockchain.hash(previous_block)
    blockchain.create_block(proof, previous_hash)
    return redirect(url_for('display_ledger'))

if __name__ == '__main__':
    app.run()