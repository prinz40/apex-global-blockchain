import hashlib
import json
from time import time
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import serialization

class SecureBlockchain:
    def __init__(self):
        self.chain = []
        self.pending_transactions = []
        self.create_block(proof=100, previous_hash='1')

    def create_block(self, proof, previous_hash):
        block = {'index': len(self.chain) + 1, 'timestamp': time(), 'transactions': self.pending_transactions, 'proof': proof, 'previous_hash': previous_hash}
        self.pending_transactions = []
        self.chain.append(block)
        return block

    def sign_transaction(self, private_key, recipient, amount):
        message = f"{recipient}{amount}".encode()
        signature = private_key.sign(message, padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH), hashes.SHA256())
        self.pending_transactions.append({'recipient': recipient, 'amount': amount, 'signature': signature.hex()})
        print("✔ Transaction Signed and Authorized!")

    # NEW BALANCE FEATURE
    def get_balance(self, address_name):
        balance = 0
        for block in self.chain:
            for tx in block['transactions']:
                if tx['recipient'] == address_name:
                    balance += tx['amount']
        return balance

# --- THE TEST ---
with open("private_key.pem", "rb") as key_file:
    my_private_key = serialization.load_pem_private_key(key_file.read(), password=None)

my_ledger = SecureBlockchain()
my_ledger.sign_transaction(my_private_key, "Family", 75)
my_ledger.create_block(proof=999, previous_hash="last_hash_here")

# --- CHECKING THE BALANCE ---
print(f"\n💰 Total Balance for 'Family': {my_ledger.get_balance('Family')} coins")
