import json 
import os

class TransactionRepository:
    def __init__(self, filename="finances.json"):
        self.filename = filename

    #load all current transactions and append new transaction as dictionary element before saving to json file
    def save(self, transaction):
        transactions = self.load()
        transactions.append(transaction.to_dict())

        with open(self.filename, "w") as f:
            json.dump(transactions, f, indent=4)

    #check if filename path exists and return empty list if not to load json content
    def load(self):
        if not os.path.exists(self.filename):
            return []
        
        with open(self.filename, "r") as f:
            return = json.load(f)