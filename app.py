from flask import Flask, render_template, request, jsonify, url_for, session, redirect, abort
import json
import sqlite3
import base

app = Flask(__name__)
app.config["SECRET_KEY"] = "defrtyres4j43ms"

@app.route('/', methods=['GET', 'POST'])
def enter():
    if request.method == "GET":
        # if base.ChekUserCreat(session["userLogged"], "eaters"):
        #     return redirect(url_for("profile", name=session["userLogged"]))
        return render_template('MainEnterAndLinkToReg.html')
    elif request.method == 'POST':
        print(base.getData("users"), 1)
        print(base.getData("eaters"), 2)
        print(base.getData("admins"), 3)
        print(base.getData("cooks"), 4)
        print(base.getData("manuOnweek"), 5)
        print(session["userLogged"])
        name = request.form["name"]
        password = request.form["password"]
        if base.findUser(name, password, "eaters"):
            if "userLogged" in session:
                print(name)
                return jsonify({'message': 'Success!', 'nextPage': f'/profile/{session["userLogged"]}'}), 200
            else:
                print(name, 2)
                session["userLogged"] = name
                print(name, 2)
                return jsonify({'message': 'Success!', 'nextPage': f'/profile/{name}'}), 200
        elif base.findUser(name, password, "cooks"):
            if "userLogged" in session:
                print(name)
                return jsonify({'message': 'Success!', 'nextPage': f'/cook/{session["userLogged"]}'}), 200
            else:
                print(name, 2)
                session["userLogged"] = name
                print(name, 2)
                return jsonify({'message': 'Success!', 'nextPage': f'/cook/{name}'}), 200
        elif base.findUser(name, password, "admins"):
            if "userLogged" in session:
                print(name)
                return jsonify({'message': 'Success!', 'nextPage': f'/admin/{session["userLogged"]}'}), 200
            else:
                print(name, 2)
                session["userLogged"] = name
                print(name, 2)
                return jsonify({'message': 'Success!', 'nextPage': f'/admin/{name}'}), 200
        return jsonify({'message': 'error'}), 400

@app.route('/registration', methods=['GET', 'POST'])
def registration():
    if request.method == "GET":
        return render_template('Registration.html')
    elif request.method == "POST":
        name = request.form["name"]
        if not base.ChekUserCreat(name, "eaters"):
            password = request.form["password"]
            tel = request.form["tel"]
            base.AddEaters(name, password, tel)
            session["userLogged"] = name
            return jsonify({'message': 'Success!', 'nextPage': f'/profile/{name}'}), 200
        return jsonify({'message': 'error'}), 400


@app.route('/profile/<name>', methods=['GET', 'POST'])
def profile(name):
    if "userLogged" not in session or session["userLogged"] != name:
        abort(401)
    return render_template('UserProfile.html')

@app.route('/manu/value', methods=['GET', 'POST'])
def manuValue():
    if request.method == "GET":
        # print(base.getManu())
        return jsonify({'manu': base.getData("manuOnweek")}), 200

@app.route('/cook/<name>', methods=['GET', 'POST'])
def cookPage(name):
    if "userLogged" not in session or session["userLogged"] != name:
        abort(401)
    if request.method == "GET":
        return render_template('Cook.html')
    elif request.method == "POST":
        return jsonify({'message': 'Success!', 'nextPage': f'/manu'}), 200

@app.route('/admin/<name>', methods=['GET', 'POST'])
def adminPage(name):
    if "userLogged" not in session or session["userLogged"] != name:
        abort(401)
    if request.method == "GET":
        return render_template('Admin.html')
    elif request.method == "POST":
        return jsonify({'message': 'Success!', 'nextPage': f'/manu'}), 200


if __name__ == '__main__':
    base.Start()
    # print(base.getData("users"), 1)
    # print(base.getData("eaters"), 2)
    # print(base.getData("admins"), 3)
    # print(base.getData("cooks"), 4)
    # print(base.getData("manuOnweek"), 5)
    # base.AddCookAndAdmin("fedr", "12345", "admins")
    # base.AddCookAndAdmin("ivan", "2345", "cooks")
    # base.AddFood("пятница", "завтрак", "1) суп\n 2) макароны\n 3) чай", "800", 10)
    # base.AddFood("понедельник", "завтрак", "1) каша\n 2) макароны\n 3) чай", "500", 5)
    # base.AddFood("вторник", "обед", "1) суп\n 2) макароны\n 3) чай", "600", 6)
    # base.AddFood("понедельник", "обед", "1) мясо\n 2) макароны\n 3) чай", "20000", 2)
    app.run(debug=True)

# 89321632184