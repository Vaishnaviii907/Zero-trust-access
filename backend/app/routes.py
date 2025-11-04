from flask import Blueprint, render_template, request, redirect, url_for, flash
from . import db
from .models import User, LoginLog
from .risk import calc_risk, map_decision
from datetime import datetime

bp = Blueprint("core", __name__)

@bp.route("/")
def home():
    return redirect(url_for("core.login"))

@bp.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username","").strip()
        email = request.form.get("email","").strip()
        password = request.form.get("password","")
        if not username or not email or not password:
            flash("All fields required")
            return render_template("register.html")
        if User.query.filter((User.username==username)|(User.email==email)).first():
            flash("Username or email already exists")
            return render_template("register.html")
        u = User(username=username, email=email)
        u.set_password(password)
        db.session.add(u)
        db.session.commit()
        flash("Registered! You can login now.")
        return redirect(url_for("core.login"))
    return render_template("register.html")

@bp.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username","").strip()
        password = request.form.get("password","")
        ip = request.headers.get("X-Forwarded-For", request.remote_addr)
        device = request.user_agent.string if request.user_agent else "unknown"

        user = User.query.filter_by(username=username).first()
        if not user or not user.check_password(password):
            # even on failure we can log attempted risk context (no user_id)
            score = calc_risk(ip, device, datetime.utcnow(), None)
            log = LoginLog(user_id=None, ip=ip, device=device, risk=score, decision="BLOCK")
            db.session.add(log); db.session.commit()
            flash("Invalid credentials")
            return render_template("login.html")

        score = calc_risk(ip, device, datetime.utcnow(), user.id)
        decision = map_decision(score)

        # update user last login fields
        user.last_login_ip = ip
        user.last_login_time = datetime.utcnow()
        db.session.commit()

        # log attempt
        log = LoginLog(user_id=user.id, ip=ip, device=device, risk=score, decision=decision)
        db.session.add(log); db.session.commit()

        return redirect(url_for("core.decision", d=decision, s=round(score,2)))
    return render_template("login.html")

@bp.route("/decision")
def decision():
    d = request.args.get("d","ALLOW")
    s = request.args.get("s","0.0")
    return render_template("decision.html", decision=d, score=s)
