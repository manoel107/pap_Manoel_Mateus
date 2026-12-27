from flask import Blueprint, render_template

home = Blueprint("home", __name__)


@home.get("/")
def index():
    return render_template("inicio.html")


@home.post("/clicked")
def clicked():
    return render_template("resposta.html")
