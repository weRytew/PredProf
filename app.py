from flask import Flask, render_template, request, jsonify, url_for, session, redirect, abort, flash
import json
import sqlite3
import base
import datetime

from base import chengEters

app = Flask(__name__)
app.config["SECRET_KEY"] = "defrtyres4j43ms"
app.permanent_session_lifetime = datetime.timedelta(minutes=3)

@app.route('/', methods=['GET', 'POST'])
def enter():
    if request.method == "GET":
        if "userLogged" in session and base.ChekUserCreat(session["userLogged"], "eaters"):
            return redirect(url_for("profile", name=session["userLogged"]))
        return render_template('MainEnterAndLinkToReg.html')
    elif request.method == 'POST':
        name = request.form["name"]
        password = request.form["password"]
        if base.findUser(name, password, "eaters"):
            if "userLogged" in session:
                print(name)
                return jsonify({'message': 'Success!', 'nextPage': f'/profile/{session["userLogged"]}'}), 200
            else:
                session.permanent = True
                session["userLogged"] = name
                session["password"] = password
                return jsonify({'message': 'Success!', 'nextPage': f'/profile/{name}'}), 200
        elif base.findUser(name, password, "cooks"):
            if "userLogged" in session:
                return jsonify({'message': 'Success!', 'nextPage': f'/cook/{session["userLogged"]}'}), 200
            else:
                session.permanent = True
                session["userLogged"] = name
                session["password"] = password
                return jsonify({'message': 'Success!', 'nextPage': f'/cook/{name}'}), 200
        elif base.findUser(name, password, "admins"):
            if "userLogged" in session:
                return jsonify({'message': 'Success!', 'nextPage': f'/admin/{session["userLogged"]}'}), 200
            else:
                session.permanent = True
                session["userLogged"] = name
                session["password"] = password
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
            session.permanent = True
            session["userLogged"] = name
            session["password"] = password
            return jsonify({'message': 'Success!', 'nextPage': f'/profile/{name}'}), 200
        return jsonify({'message': 'error'}), 400


@app.route('/profile/<name>', methods=['GET', 'POST'])
def profile(name):
    if "userLogged" not in session:
        print("assa")
        return redirect(url_for("enter"))
    if session["userLogged"] != name:
        print("fdfdf")
        return redirect(url_for("enter"))
        abort(401)
    if request.method == "GET":
        print(session["userLogged"], session["password"])
        dataUser = base.getDataEters(session["userLogged"], session["password"])
        balans = dataUser[6]
        allergens = dataUser[4]
        if allergens == None:
            allergens = ["тут пок ничего нет"]
        else:
            allergens = allergens.split()
        return render_template('UserProfile.html', payment=dataUser[5].split(","), balans=int(dataUser[-1]),
                               allergens=dataUser[4].split(),
                               comments="/comments")
    if request.method == "POST":
        print("d")

@app.route('/pay', methods=['POST'])
def pay():
    if "userLogged" not in session:
        return redirect(url_for("enter"))
    if request.method == "POST":
        dataUser = base.getDataEters(session["userLogged"], session["password"])
        a = request.form.items()
        k = []
        for i in a:
            k.append(i[0])
            print(i, 121313)
        payment = countThePrice(k, dataUser)
        manu = base.getData("manuOnweek")
        print(manu, 2323234532454353566436356)
        print(payment, 19342)
        if type(payment) is not str and len(payment) == 1:
            flash("выбран уже купленный товар")
        elif type(payment) is not str and len(payment) == 2:
            flash("выбран товар которого нет в наличии")
        elif type(payment) is not str and len(payment) == 3:
            flash("недостаточно средств для покупки")
        return redirect(url_for("profile", name=session["userLogged"]))

def countThePrice(tochtokupili, dataUser):
    arrayWithIDday = ["monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    arrayWithTrans = ["понедельник", "вторник", "среда", "четверг", "пятница", "суббота", "воскресенье"]
    manu = base.getData("manuOnweek")
    chena = 0
    k = []
    for i in tochtokupili:
        meal = "обед"
        ruday = arrayWithTrans[arrayWithIDday.index(i[:len(i)-1])]
        if i[-1] == "Z":
            meal = "завтрак"
        elif i[-1] == "O":
            meal = "обед"
        for j in manu:
            print(manu, "dssd")
            if ruday in j and meal in j:
                if (ruday + " " + meal) in dataUser[5]:
                    return [False]
                if int(j[-1]) == 0:
                    return (False, False)
                k.append([ruday, meal])
                chena += int(j[3])
    print(manu, 1212)
    payment = ""
    if int(dataUser[-1]) - chena < 0:
        return (False, False, False)
    for i in k:
        meal = i[1]
        ruday = i[0]
        for j in manu:
            if ruday in j and meal in j:
                payment = payment + ruday + " " + meal + ","
    base.chengEters(session["userLogged"], session["password"], "balans", int(dataUser[-1]) - chena)
    base.chengEters(session["userLogged"], session["password"], "payment", dataUser[5] + payment)
    for i in k:
        base.payFood(i[0], i[1])
    return payment

@app.route('/comments', methods=['GET', 'POST'])
def comments():
    print(base.getData("comments"), 1)
    print("sdsdsd")
    if request.method == "GET":
        comments = base.getAllComments()
        print(comments)
        return render_template('comments.html', comments=comments)
    if request.method == "POST":
        print("dfdfdfdfdfdfdf")
        if "userLogged" not in session:
            return redirect(url_for("enter"))
        print(request.form["text"])
        base.addComments(session["userLogged"], request.form["text"])
        comments = base.getAllComments()
        if comments == None:
            comments = ["тут пок нечего нет"]
        return render_template('comments.html', comments=comments)

@app.route("/addAlergens", methods=["POST"])
def addAlergens():
    if request.method == "POST":
        if "userLogged" not in session:
            return redirect(url_for("enter"))
        beforCheng = base.getDataEters(session["userLogged"], session["password"])
        allergens = beforCheng[4] + " " + request.form["alergens"]
        base.chengEters(session["userLogged"], session["password"], "allergens", allergens)
        allergens = allergens.split()
        print(allergens)
        return render_template('UserProfile.html', balans=int(beforCheng[-1]), allergens=allergens, comments="/comments")

@app.route('/getMany/', methods=['POST'])
def getMany():
    if request.method == "POST":
        print("dfdfdfdfdfdfdf")
        if "userLogged" not in session:
            return redirect(url_for("enter"))
        print(request.form["colMoney"])
        beforCheng = base.getDataEters(session["userLogged"], session["password"])
        print(beforCheng)
        allergens = beforCheng[4]
        newValue = beforCheng[-1] + int(request.form["colMoney"])
        base.chengEters(session["userLogged"], session["password"], "balans", newValue)
        beforCheng = base.getDataEters(session["userLogged"], session["password"])
        print(beforCheng)
        return render_template('UserProfile.html', balans=newValue, allergens=allergens, comments="/comments")


@app.route('/manu/value', methods=['GET'])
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
    print(base.getData("comments"), 1)
    print(base.getData("eaters"), 2)
    print(base.getData("admins"), 3)
    print(base.getData("cooks"), 4)
    print(base.getData("manuOnweek"), 5)
    base.AddCookAndAdmin("fedr", "12345", "admins")
    base.AddCookAndAdmin("ivan", "2345", "cooks")
    base.AddFood("пятница", "завтрак", "1) суп\n 2) макароны\n 3) чай", "800", 10)
    base.AddFood("понедельник", "завтрак", "1) каша\n 2) макароны\n 3) чай", "500", 5)
    base.AddFood("вторник", "обед", "1) суп\n 2) макароны\n 3) чай", "600", 6)
    base.AddFood("понедельник", "обед", "1) мясо\n 2) макароны\n 3) чай", "20000", 2)
    app.run(debug=True)

# 89321632184