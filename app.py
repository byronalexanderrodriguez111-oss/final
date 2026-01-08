from flask import Flask, render_template, redirect, url_for, request, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

# ---------------- CONFIG ----------------
app = Flask(__name__)
app.config["SECRET_KEY"] = "ecosmart_secret_key"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///ecosmart.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# ---------------- MODELO ----------------
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)

# ---------------- CREAR BD ----------------
with app.app_context():
    db.create_all()

# ---------------- RUTAS ----------------

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/plastico")
def plastico():
    return render_template("plastico.html")

@app.route("/papel")
def papel():
    return render_template("papel.html")

@app.route("/vidrio")
def vidrio():
    return render_template("vidrio.html")

# ---------------- LOGIN ----------------

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):
            session["user_id"] = user.id
            session["user_name"] = user.name
            return redirect(url_for("index"))

        return "Correo o contraseña incorrectos"

    return render_template("login.html")

# ---------------- REGISTRO ----------------

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = generate_password_hash(request.form["password"])

        if User.query.filter_by(email=email).first():
            return "El correo ya está registrado"

        new_user = User(
            name=name,
            email=email,
            password=password
        )

        db.session.add(new_user)
        db.session.commit()

        return redirect(url_for("login"))

    return render_template("register.html")

# ---------------- LOGOUT ----------------

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# ---------------- EJECUCIÓN ----------------

if __name__== "__main__":
    app.run(debug=True)