from flask import Flask, request, jsonify
from modules.bulk_transfer_manager import BulkTransferManager

app = Flask(__name__)
manager = BulkTransferManager()

@app.route('/')
def home():
    return "AutonSol Bot is running!"

@app.route('/transfer', methods=['POST'])
def transfer():
    data = request.get_json()
    sender = data.get("sender")
    receivers = data.get("receivers")
    token_mint = data.get("token_mint")
    amount = data.get("amount")

    if not sender or not receivers or not token_mint or not amount:
        return jsonify({"error": "Missing parameters"}), 400

    result = manager.bulk_transfer(sender, receivers, token_mint, amount)
    return jsonify(result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
