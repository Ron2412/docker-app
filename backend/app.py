from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return "Welcome to the Flask App!"


@app.route('/submit', methods=['POST'])
def submit():
    username = request.form.get('username')
    password = request.form.get('password')
    email = request.form.get('email')
    
    # Here you can add code to process/store the data as needed
    
    return render_template_string('<h2>Success!</h2><p>Username: {{username}}</p><p>Email: {{email}}</p><a href="http://localhost:3000">Go Back</a>', username=username, email=email)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)