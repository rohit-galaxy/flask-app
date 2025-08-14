import sys, os
from flask import Flask, render_template, request, jsonify, redirect 

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

template_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../templates'))
static_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../static'))

app = Flask(__name__, template_folder=template_path, static_folder=static_path)

from models.create import insert_user
from models.retrieve import get_all_users

@app.route('/')
def home():
    return render_template('home.html', title="Home")

@app.route('/about')
def about():
    return render_template('about.html', title="About Us")

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        return redirect('/contact')
    return render_template('contact.html', title="Contact Us")

@app.route('/data')
def user_data():
    return render_template('data.html', title="User Data")

@app.route('/api/users', methods=['GET'])
def api_get_users():
    data = get_all_users()
    return jsonify(data)

@app.route('/api/users', methods=['POST'])
def api_add_user():
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    status = data.get('status')

    success = insert_user(name, email, status)

    if not success:
        return jsonify({'message': 'Email already exists'}), 409  

    return jsonify({'message': 'User added successfully'}), 201

