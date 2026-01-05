from flask import Flask, render_template, request, jsonify, url_for
import json
import sqlite3
import base

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def enter():
    if request.method == "GET":
        return render_template('MainEnterAndLinkToReg.html')
    elif request.method == 'POST':
        name = request.form["name"]
        password = request.form["password"]
        if base.ChekUserEnter(name, password):
            return jsonify({'message': 'Success!', 'nextPage': f'/manu/{name}'}), 200
        return jsonify({'message': 'error'}), 400

@app.route('/registration', methods=['GET', 'POST'])
def registration():
    return render_template('Registration.html')

@app.route('/manu/<name>', methods=['GET', 'POST'])
def manu(name):
    return render_template('UserManu.html')

if __name__ == '__main__':
    base.Start()
    app.run(debug=True)