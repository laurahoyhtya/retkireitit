import math
import re
import secrets
import sqlite3

from flask import Flask
from flask import abort, flash, redirect, render_template, request, session, url_for
import markupsafe

import config
import reports
import routes
import users


app = Flask(__name__)
app.secret_key = config.SECRET_KEY

REPORT_CONDITIONS = ("Hyvä", "Tyydyttävä", "Huono")


def require_login():
    if "user_id" not in session:
        abort(403)


def check_csrf():
    if "csrf_token" not in request.form:
        abort(403)
    if "csrf_token" not in session:
        abort(403)
    if request.form["csrf_token"] != session["csrf_token"]:
        abort(403)


def require_route_owner(route_id):
    route = routes.get_route(route_id)
    if not route:
        abort(404)
    if route["user_id"] != session["user_id"]:
        abort(403)
    return route


def get_selected_class_ids():
    return [int(entry) for entry in request.form.getlist("classes")
            if entry.isdigit()]


def validate_route_classes(all_classes):
    selected_classes = request.form.getlist("classes")
    error_message = (
        "Valitse yksi annetuista vaihtoehdoista jokaisesta luokittelusta"
    )

    if len(selected_classes) != len(all_classes):
        return None, [error_message]

    valid_classes = {}
    for class_title, options in all_classes.items():
        for option in options:
            valid_classes[str(option["id"])] = class_title

    if any(entry not in valid_classes for entry in selected_classes):
        return None, [error_message]

    selected_titles = [valid_classes[entry] for entry in selected_classes]
    if (len(set(selected_classes)) != len(selected_classes) or
            len(set(selected_titles)) != len(selected_titles)):
        return None, [error_message]

    class_ids = [int(entry) for entry in selected_classes]
    return class_ids, []


def get_route_form_data(all_classes):
    name = request.form["name"].strip()
    area = request.form["area"].strip()
    start_point = request.form["start_point"].strip()
    length_text = request.form["length_km"].strip()
    description = request.form["description"].strip()

    error_messages = []
    length_km = None
    if not name or len(name) > 100:
        error_messages.append("Reitin nimen tulee olla 1–100 merkkiä pitkä")
    if not area or len(area) > 100:
        error_messages.append("Alueen tulee olla 1–100 merkkiä pitkä")
    if not start_point or len(start_point) > 100:
        error_messages.append(
            "Lähtöpaikan tulee olla 1–100 merkkiä pitkä"
        )
    if not re.fullmatch(r"[0-9]{1,4}([.][0-9]{1,2})?", length_text):
        error_messages.append("Anna pituus kilometreinä, esimerkiksi 5.5")
    else:
        length_km = float(length_text)
        if length_km <= 0 or length_km > 1000:
            error_messages.append(
                "Pituuden tulee olla yli 0 ja enintään 1000 kilometriä"
            )

    if not description or len(description) > 5000:
        error_messages.append("Kuvauksen tulee olla 1–5000 merkkiä pitkä")

    class_ids, class_errors = validate_route_classes(all_classes)
    error_messages += class_errors

    data = {
        "name": name,
        "area": area,
        "start_point": start_point,
        "length_km": length_km,
        "description": description
    }
    return data, class_ids, error_messages


def render_route_page(route, filled_report=None, report_errors=None):
    route_classes = routes.get_classes(route["id"])
    route_reports = reports.get_reports(route["id"])
    return render_template("show_route.html", route=route,
                           classes=route_classes,
                           reports=route_reports,
                           conditions=REPORT_CONDITIONS,
                           filled_report=filled_report or {},
                           report_errors=report_errors or [])


@app.template_filter()
def show_lines(content):
    content = str(markupsafe.escape(content))
    content = content.replace("\n", "<br />")
    return markupsafe.Markup(content)


@app.errorhandler(403)
def forbidden(_error):
    return render_template(
        "error.html",
        title="Pääsy kielletty",
        message="Sinulla ei ole oikeutta tähän toimintoon."
    ), 403


@app.errorhandler(404)
def not_found(_error):
    return render_template(
        "error.html",
        title="Sivua ei löytynyt",
        message="Pyytämääsi sivua tai kohdetta ei löytynyt."
    ), 404


@app.route("/")
@app.route("/<int:page>")
def index(page=1):
    page_size = 10
    route_count = routes.get_route_count()
    page_count = math.ceil(route_count / page_size)
    page_count = max(page_count, 1)

    if page < 1:
        return redirect("/1")
    if page > page_count:
        return redirect("/" + str(page_count))

    all_routes = routes.get_routes(page, page_size)
    return render_template("index.html", routes=all_routes,
                           page=page, page_count=page_count)


@app.route("/find_route")
@app.route("/find_route/<int:page>")
def find_route(page=1):
    query = request.args.get("query", "").strip()
    error_messages = []
    page_count = 1

    if len(query) > 100:
        error_messages.append("Hakusana saa olla enintään 100 merkkiä pitkä")
        results = []
    elif not query:
        if page != 1:
            return redirect("/find_route")
        results = []
    else:
        page_size = 10
        result_count = routes.get_search_result_count(query)
        page_count = math.ceil(result_count / page_size)
        page_count = max(page_count, 1)

        if page < 1:
            return redirect(url_for("find_route", page=1, query=query))
        if page > page_count:
            return redirect(url_for("find_route", page=page_count,
                                    query=query))

        results = routes.find_routes(query, page, page_size)

    return render_template("find_route.html", query=query, results=results,
                           errors=error_messages, page=page,
                           page_count=page_count)


@app.route("/user/<int:user_id>")
def show_user(user_id):
    user = users.get_user(user_id)
    if not user:
        abort(404)
    user_routes = users.get_routes(user_id)
    user_reports = users.get_reports(user_id)
    return render_template("show_user.html", user=user,
                           routes=user_routes, reports=user_reports)


@app.route("/route/<int:route_id>")
def show_route(route_id):
    route = routes.get_route(route_id)
    if not route:
        abort(404)
    return render_route_page(route)


@app.route("/new_route")
def new_route():
    require_login()
    all_classes = routes.get_all_classes()
    return render_template("new_route.html", filled={},
                           classes=all_classes, selected_class_ids=[],
                           errors=[])


@app.route("/create_route", methods=["POST"])
def create_route():
    require_login()
    check_csrf()

    all_classes = routes.get_all_classes()
    data, class_ids, error_messages = get_route_form_data(all_classes)
    if error_messages:
        return render_template(
            "new_route.html",
            filled=request.form,
            classes=all_classes,
            selected_class_ids=get_selected_class_ids(),
            errors=error_messages
        )

    route_id = routes.add_route(data, session["user_id"], class_ids)
    flash("Reitti lisättiin")
    return redirect("/route/" + str(route_id))


@app.route("/edit_route/<int:route_id>")
def edit_route(route_id):
    require_login()
    route = require_route_owner(route_id)

    all_classes = routes.get_all_classes()
    selected_class_ids = routes.get_class_ids(route_id)
    return render_template("edit_route.html", route_id=route_id,
                           filled=route, classes=all_classes,
                           selected_class_ids=selected_class_ids,
                           errors=[])


@app.route("/update_route", methods=["POST"])
def update_route():
    require_login()
    check_csrf()

    route_id = request.form["route_id"]
    require_route_owner(route_id)

    all_classes = routes.get_all_classes()
    data, class_ids, error_messages = get_route_form_data(all_classes)
    if error_messages:
        return render_template(
            "edit_route.html",
            route_id=route_id,
            filled=request.form,
            classes=all_classes,
            selected_class_ids=get_selected_class_ids(),
            errors=error_messages
        )

    routes.update_route(route_id, data, class_ids)
    flash("Reitin tiedot päivitettiin")
    return redirect("/route/" + str(route_id))


@app.route("/remove_route/<int:route_id>", methods=["GET", "POST"])
def remove_route(route_id):
    require_login()

    route = require_route_owner(route_id)

    if request.method == "GET":
        return render_template("remove_route.html", route=route)

    check_csrf()
    if "remove" in request.form:
        routes.remove_route(route_id)
        flash("Reitti poistettiin")
        return redirect("/")
    return redirect("/route/" + str(route_id))


@app.route("/create_report", methods=["POST"])
def create_report():
    require_login()
    check_csrf()

    route_id = request.form.get("route_id")
    route = routes.get_route(route_id)
    if not route:
        abort(404)

    rating_text = request.form["rating"]
    trail_condition = request.form["trail_condition"]
    content = request.form["content"].strip()

    error_messages = []
    if not re.fullmatch(r"[1-5]", rating_text):
        error_messages.append("Anna arvosana väliltä 1–5")
    if trail_condition not in REPORT_CONDITIONS:
        error_messages.append(
            "Valitse reitin kunto annetuista vaihtoehdoista"
        )
    if len(content) > 2000:
        error_messages.append(
            "Raportin havaintojen tulee olla enintään 2000 merkkiä pitkät"
        )

    if error_messages:
        return render_route_page(route, request.form, error_messages)

    reports.add_report(route_id, session["user_id"], int(rating_text),
                       trail_condition, content)
    flash("Retkiraportti lisättiin")
    return redirect("/route/" + str(route_id) + "#reports")


@app.route("/remove_report/<int:report_id>", methods=["GET", "POST"])
def remove_report(report_id):
    require_login()

    report = reports.get_report(report_id)
    if not report:
        abort(404)
    if report["user_id"] != session["user_id"]:
        abort(403)

    if request.method == "GET":
        return render_template("remove_report.html", report=report)

    check_csrf()
    if "remove" in request.form:
        reports.remove_report(report_id)
        flash("Retkiraportti poistettiin")
    return redirect("/route/" + str(report["route_id"]) + "#reports")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return render_template("register.html", filled={}, errors=[])

    username = request.form["username"].strip()
    password1 = request.form["password1"]
    password2 = request.form["password2"]

    error_messages = []
    username_chars = username.replace("_", "")
    if not 3 <= len(username) <= 16 or not username_chars.isalnum():
        error_messages.append(
            "Tunnuksessa tulee olla 3–16 kirjainta, numeroa tai alaviivaa"
        )
    if not 8 <= len(password1) <= 100:
        error_messages.append("Salasanan tulee olla 8–100 merkkiä pitkä")
    if password1 != password2:
        error_messages.append("Salasanat eivät ole samat")

    if error_messages:
        return render_template(
            "register.html",
            filled={"username": username},
            errors=error_messages
        )

    try:
        users.create_user(username, password1)
    except sqlite3.IntegrityError:
        return render_template(
            "register.html",
            filled={"username": username},
            errors=["Tunnus on jo varattu"]
        )

    flash("Tunnus luotiin. Voit nyt kirjautua sisään")
    return redirect("/login")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html", filled={})

    username = request.form["username"].strip()
    password = request.form["password"]
    if len(username) > 16 or len(password) > 100:
        user_id = None
    else:
        user_id = users.check_login(username, password)

    if not user_id:
        flash("VIRHE: Väärä tunnus tai salasana")
        return render_template("login.html", filled={"username": username})

    session.clear()
    session["user_id"] = user_id
    session["username"] = username
    session["csrf_token"] = secrets.token_hex(16)
    flash("Kirjautuminen onnistui")
    return redirect("/")


@app.route("/logout", methods=["POST"])
def logout():
    require_login()
    check_csrf()
    session.clear()
    return redirect("/")
