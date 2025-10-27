import json
# Removed 'import logging' (Fix 4: Flake8 F401)
from datetime import datetime

# Global variable
stock_data = {}

# Fix 3: Changed default 'logs=[]' to 'logs=None' 
def addItem(item="default", qty=0, logs=None):
    # Initialize a new list if one wasn't provided
    if logs is None:
        logs = []
    
    if not item:
        return

    # Bonus Fix: Add type checking for robustness
    try:
        current_qty = stock_data.get(item, 0)
        stock_data[item] = current_qty + int(qty)
        
        # Bonus Fix: Use f-string for cleaner output 
        logs.append(f"{datetime.now()}: Added {qty} of {item}")
        
    except (ValueError, TypeError):
        # This catches errors if qty is not a number, like "ten"
        print(f"Error: Invalid quantity '{qty}' for item '{item}'. Skipping.")

def removeItem(item, qty):
    try:
        # Bonus Fix: Add type checking for robustness
        stock_data[item] -= int(qty)
        if stock_data[item] <= 0:
            del stock_data[item]
    # Fix 2: Replaced bare 'except:' with 'except KeyError:' 
    except KeyError:
        # This gracefully handles trying to remove an item that doesn't exist
        print(f"Warning: Item '{item}' not in stock, cannot remove.")
    except (ValueError, TypeError):
        print(f"Error: Invalid quantity '{qty}' for item '{item}'. Skipping.")


def getQty(item):
    # Bonus Fix: Use .get() for safe access to avoid KeyErrors
    return stock_data.get(item, 0)

def loadData(file="inventory.json"):
    # Bonus Fix: Use 'with open()' for safe file handling [cite: 76]
    try:
        with open(file, "r") as f:
            global stock_data
            # Use json.load() to read from a file object
            stock_data = json.load(f)
    except FileNotFoundError:
        print(f"Info: {file} not found. Starting with an empty inventory.")
        stock_data = {}
    except json.JSONDecodeError:
        print(f"Error: Could not read {file}. Starting with an empty inventory.")
        stock_data = {}

def saveData(file="inventory.json"):
    # Bonus Fix: Use 'with open()' for safe file handling [cite: 76]
    with open(file, "w") as f:
        # Use json.dump() to write to a file object
        # Added 'indent=4' for readable JSON
        json.dump(stock_data, f, indent=4)

def printData():
    print("Items Report")
    # Bonus Fix: Use .items() to iterate over keys and values
    for item, qty in stock_data.items():
        # Bonus Fix: Use f-string
        print(f"{item} -> {qty}")

def checkLowItems(threshold=5):
    result = []
    # Bonus Fix: Use .items()
    for item, qty in stock_data.items():
        if qty < threshold:
            result.append(item)
    return result

def main():
    # This list will be used to demonstrate the 'logs' fix
    session_logs = []
    
    loadData() # Start by loading any existing data
    
    addItem("apple", 10, session_logs)
    addItem("banana", 20, session_logs)
    addItem(123, "ten", session_logs)  # This invalid add is now handled
    
    removeItem("apple", 3)
    removeItem("orange", 1) # This invalid remove is now handled
    
    print("Apple stock:", getQty("apple"))
    print("Low items:", checkLowItems(10))
    
    saveData()
    printData()
    
    print("\n--- Session Logs ---")
    for entry in session_logs:
        print(entry)

    # Fix 1: Removed 'eval("print('eval used')")' (Bandit B307)

main()