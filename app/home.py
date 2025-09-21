from flask import Blueprint, redirect, render_template

home = Blueprint("home", __name__)


@home.route("/")
def sheep():
    return render_template("home.html")
