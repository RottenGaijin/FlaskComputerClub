import sqlite3

from flask import Flask, render_template, request, g, flash, abort, redirect, url_for
from flask_login import current_user, login_user, logout_user, LoginManager
from config import db, app
from model import Client, Computer, Session, Role, Rate, Room
from flask_login import LoginManager, login_user, login_required, logout_user, current_user, fresh_login_required


login_manager = LoginManager(app)
login_manager.init_app(app)


@login_manager.user_loader
def load_user(user_id):
    return Client.query.get(int(user_id))


@app.route("/")
def index():
    return render_template('index.html')


@app.route("/admin/computeradd", methods=["POST", "GET"])
@fresh_login_required
def add_computer():
    if request.method == "POST":
        processor = request.form["processor"]
        videocard = request.form["videocard"]
        ramVolume = request.form["ramVolume"]
        newComputer = Computer(processor=processor, videocard=videocard, ramVolume=ramVolume)

        try:
            db.session.add(newComputer)
            db.session.commit()
            return render_template('index.html')
        except:
            return "Произошла ошибка при добавлении"

    else:
        newComputer = Computer(processor ="Intel Core i5 9600kf", videocard="MSI RTX 2060SUPER 8gb",
                               ram_volume=16)
        db.session.add(newComputer)
        db.session.commit()
        newComputer = Computer(processor="Intel Core i7 9700KF", videocard="Gigabyte RTX 2070SUPER",
                               ram_volume=32)
        db.session.add(newComputer)
        db.session.commit()
        newComputer = Computer(processor="Intel Core i5 9600KF", videocard="MSI RTX 2060SUPER 8gb",
                               ram_volume=16)
        db.session.add(newComputer)
        db.session.commit()
        newComputer = Computer(processor="Intel Original Core i7 9700KF", videocard="RTX 2080SUPER",
                               ram_volume=32)
        db.session.add(newComputer)
        db.session.commit()
        return render_template('computeradd.html')


@app.route("/admin")
@fresh_login_required
def admin():
    if current_user.id == 1:
        users = Client.query.all()
        return render_template('admin.html', articles=users)
    else:
        return render_template('index.html')


@app.route("/admin/roomadd", methods=["POST", "GET"])
@fresh_login_required
def add_computertype():
    if request.method == "POST":
        roomName = request.form["name"]
        price = request.form["price"]
        img = request.form["img"]
        address = request.form["address"]
        rateId = request.form["rate"]
        computerId = request.form["computer"]
        newRoom = Room(name = roomName,price = price, img=img, address=address , computer_in_room = computerId, room_rate = rateId)
        try:
            db.session.add(newRoom)
            db.session.commit()
            return render_template('index.html')
        except:
            return "Произошла ошибка при добавлении"
    else:
        newRoom = Room(name="Open Space", price=400, img="logo.jpg", computer_in_room=1, room_rate=2, address="Большой проспект ВО, 18. Вход с Волжского переулка, 5")
        db.session.add(newRoom)
        db.session.commit()
        newRoom = Room(name="Open Space", price=500, img="logo.jpg", computer_in_room=1, room_rate=3,
                       address="Большой проспект ВО, 18. Вход с Волжского переулка, 5")
        db.session.add(newRoom)
        db.session.commit()
        return render_template('roomadd.html')


@app.route("/admin/rateadd", methods=["POST", "GET"])
@fresh_login_required
def add_rate():
    if request.method == "POST":
        rate_name = request.form["name"]
        desc = request.form["desc"]
        new_rate = Rate(rate_name = rate_name, desc=desc)
        try:
            db.session.add(new_rate)
            db.session.commit()
            return render_template('index.html')
        except:
            return "Произошла ошибка при добавлении"
    else:
        newRate = Rate(rate_name="Ночной", desc="22:00-8:00")
        db.session.add(newRate)
        db.session.commit()
        newRate = Rate(rate_name="3 Часа", desc="8:00-22:00 по пн-пт")
        db.session.add(newRate)
        db.session.commit()
        newRate = Rate(rate_name="5 часа", desc="8:00-22:00 по пн-пт")
        db.session.add(newRate)
        db.session.commit()
        newRate = Rate(rate_name="час", desc="Всегда")
        db.session.add(newRate)
        db.session.commit()
        return render_template('rateadd.html')


@app.route("/admin/roleadd", methods=["POST", "GET"])
@fresh_login_required
def add_role():
    if request.method == "POST":
        nameToCLass = request.form["name"]
        newRole = Role(name=nameToCLass)

        try:
            db.session.add(newRole)
            db.session.commit()
            return render_template('index.html')
        except:
            return "Произошла ошибка при добавлении"
    else:
        return render_template('roleadd.html')


@app.route("/rooms")
def computers():
    comp = Room.query.all()
    return render_template('rooms.html', articles=comp)


@app.route("/login", methods=["POST", "GET"])
def login():
    if request.method == 'POST':
        username = request.form.get('login')
        password = request.form.get('password')

        try:
            user = Client.query.filter_by(login=username).first()
            if user and user.check_password(password):
                login_user(user)
                return render_template("index.html")
            else:
                return "Invalid username or password"  # Add this line
        except sqlite3.Error as e:
            print("Error getting data from DB: " + str(e))
            return render_template("auth.html")

    else:
        return render_template("auth.html")


@app.route("/register", methods=["POST", "GET"])
def register():
    if request.method == "POST":
        log = request.form["loginReg"]
        pswrd = request.form["passwordReg"]
        email = request.form["email"]
        roleId = 0

        newClient = Client(login=log, password=pswrd, email=email, role_id=roleId)

        try:
            db.session.add(newClient)
            db.session.commit()
            return render_template('index.html')
        except:
            return "Произошла ошибка при добавлении"

    return render_template("registration.html")


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)