from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# --- Your original Logic Constants ---
MAX_LINES = 3
SYMBOL_COUNT = {"A": 2, "B": 4, "C": 6, "D": 8}
SYMBOL_VALUE = {"A": 5, "B": 4, "C": 3, "D": 2}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/spin', methods=['POST'])
def spin():
    data = request.json
    balance = data.get('balance')
    lines = data.get('lines')
    bet = data.get('bet')

    total_bet = lines * bet
    if total_bet > balance:
        return jsonify({"error": "Insufficient funds"}), 400

    # Generate the spin (Your logic)
    all_symbols = [s for s, count in SYMBOL_COUNT.items() for _ in range(count)]
    columns = []
    for _ in range(3): # 3 columns
        column = random.sample(all_symbols, 3) # Pick 3 unique symbols per reel
        columns.append(column)

    # Check winnings
    winnings = 0
    winning_lines = []
    for line in range(lines):
        if columns[0][line] == columns[1][line] == columns[2][line]:
            winnings += SYMBOL_VALUE[columns[0][line]] * bet
            winning_lines.append(line + 1)

    new_balance = balance - total_bet + winnings
    
    return jsonify({
        "reels": columns,
        "winnings": winnings,
        "winning_lines": winning_lines,
        "new_balance": new_balance
    })

if __name__ == '__main__':
    app.run(debug=True)