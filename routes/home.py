from flask import Blueprint, render_template

home = Blueprint("home", __name__)


@home.get("/")
def index():
    return render_template("inicio.html")


@home.get("/equipamentos")
def equipment():
    return render_template("equipamentos.html")


@home.get("/consultoria")
def consulting():
    return render_template("consultoria.html")


@home.get("/nutricao")
def nutrition():
    return render_template("nutricao.html")


@home.get("/saude")
def health():
    return render_template("saude.html")


@home.get("/musculacao")
def strength_training():
    return render_template("musculacao.html")


@home.post("/clicked")
def clicked():
    return render_template("resposta.html")
