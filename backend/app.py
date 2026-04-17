from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
# Enable CORS so the frontend can communicate with the backend
CORS(app) 

@app.route('/submit', methods=['POST'])
def submit():
    data = request.json
    name = data.get('name', 'Guest')
    email = data.get('email', 'No email provided')
    
    # Process the data (you can add database logic here later)
    response_msg = f"Success! Received data for {name} ({email}) from the Node.js frontend."
    
    return jsonify({"message": response_msg, "status": "success"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)