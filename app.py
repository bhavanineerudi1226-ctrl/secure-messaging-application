import os
from flask import Flask, jsonify, render_template, request, session, redirect, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash
from db import db, User, Message
from crypto_utils import encrypt_text, decrypt_text

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-only-change-me")
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL", "sqlite:///messages.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["MESSAGE_KEY"] = os.getenv("MESSAGE_KEY", "")
db.init_app(app)
with app.app_context():
    db.create_all()

def current_user():
    return db.session.get(User, session.get("user_id")) if session.get("user_id") else None

@app.get("/")
def index():
    return render_template("index.html", user=current_user())

@app.post("/register")
def register():
    username=request.form.get("username","").strip()
    password=request.form.get("password","")
    if len(username)<3 or len(password)<10:
        flash("Use a username of at least 3 characters and password of at least 10 characters.")
        return redirect(url_for("index"))
    if User.query.filter_by(username=username).first():
        flash("That username is already registered.")
        return redirect(url_for("index"))
    user=User(username=username,password_hash=generate_password_hash(password))
    db.session.add(user);db.session.commit()
    session["user_id"]=user.id
    return redirect(url_for("inbox"))

@app.post("/login")
def login():
    user=User.query.filter_by(username=request.form.get("username","").strip()).first()
    if not user or not check_password_hash(user.password_hash,request.form.get("password","")):
        flash("Invalid username or password.")
        return redirect(url_for("index"))
    session["user_id"]=user.id
    return redirect(url_for("inbox"))

@app.get("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

@app.get("/inbox")
def inbox():
    user=current_user()
    if not user:return redirect(url_for("index"))
    rows=Message.query.filter((Message.sender_id==user.id)|(Message.recipient_id==user.id)).order_by(Message.created_at.desc()).all()
    messages=[]
    for m in rows:
        try: body=decrypt_text(m.ciphertext,app.config["MESSAGE_KEY"])
        except Exception: body="[Unable to decrypt: check MESSAGE_KEY]"
        messages.append({"from":m.sender.username,"to":m.recipient.username,"body":body,"at":m.created_at.isoformat()})
    return render_template("inbox.html",user=user,messages=messages)

@app.post("/api/messages")
def send_message():
    user=current_user()
    if not user:return jsonify({"error":"Login required"}),401
    data=request.get_json(silent=True) or {}
    recipient=User.query.filter_by(username=(data.get("to") or "").strip()).first()
    body=(data.get("message") or "").strip()
    if not recipient or not body or len(body)>2000:return jsonify({"error":"Valid recipient and message (1-2000 chars) required"}),400
    key=app.config["MESSAGE_KEY"]
    if not key:return jsonify({"error":"Set MESSAGE_KEY in environment before sending messages"}),503
    row=Message(sender_id=user.id,recipient_id=recipient.id,ciphertext=encrypt_text(body,key))
    db.session.add(row);db.session.commit()
    return jsonify({"status":"sent","message_id":row.id}),201

@app.get("/api/messages")
def api_messages():
    user=current_user()
    if not user:return jsonify({"error":"Login required"}),401
    rows=Message.query.filter((Message.sender_id==user.id)|(Message.recipient_id==user.id)).order_by(Message.created_at.desc()).all()
    out=[]
    for m in rows:
        try: body=decrypt_text(m.ciphertext,app.config["MESSAGE_KEY"])
        except Exception: body="[decryption failed]"
        out.append({"from":m.sender.username,"to":m.recipient.username,"message":body,"created_at":m.created_at.isoformat()})
    return jsonify(out)

if __name__=="__main__":
    app.run(debug=False)
