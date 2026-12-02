import os
import sqlite3
from flask import Blueprint, abort, request, session
from werkzeug.security import generate_password_hash, check_password_hash
from db import database

auth = Blueprint("auth", __name__)


def credentials():
    data = request.get_json()
    if not isinstance(data, dict):
        abort(400)
    login, password = data.get("login"), data.get("password")
    if not isinstance(login, str) or not 1 <= len(login.strip()) <= 60:
        abort(422, "Укажите логин")
    if not isinstance(password, str) or not 8 <= len(password) <= 128:
        abort(422, "Длина пароля от 8 до 128 символов")
    return login.strip(), password


@auth.post("/auth/register")
def register():
    login, password = credentials()
    db = database()
    try:
        with db:
            row = db.execute("INSERT INTO users(login,password_hash) VALUES (?,?)",
                             (login, generate_password_hash(password, method="pbkdf2:sha256")))
    except sqlite3.IntegrityError:
        abort(409, "Логин занят")
    return {"id": row.lastrowid, "login": login}, 201


@auth.post("/auth/login")
def sign_in():
    login, password = credentials()
    user = database().execute("SELECT * FROM users WHERE login=?", (login,)).fetchone()
    if user is None or not check_password_hash(user["password_hash"], password):
        abort(401, "Неверные учётные данные")
    session.clear()
    session["uid"] = user["id"]
    session.permanent = True
    return {"id": user["id"]}


@auth.post("/auth/logout")
def logout():
    session.clear()
    return "", 204


def current_user():
    if "uid" not in session:
        abort(401, "Требуется вход")
    return session["uid"]


@auth.route("/profiles/<int:user_id>", methods=["GET", "PUT"])
def profile(user_id):
    actor = current_user()
    db = database()
    if request.method == "PUT":
        if actor != user_id:
            abort(403, "Редактировать профиль может только владелец")
        data = request.get_json()
        if not isinstance(data, dict) or not isinstance(data.get("city"), str) or len(data["city"]) > 80:
            abort(422, "Укажите город длиной до 80 символов")
        with db:
            db.execute("UPDATE users SET city=? WHERE id=?", (data["city"], user_id))
    row = db.execute("SELECT id,login,city FROM users WHERE id=?", (user_id,)).fetchone()
    if row is None:
        abort(404)
    return dict(row)
