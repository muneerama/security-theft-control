from flask import Flask, render_template, request, redirect, url_for, session
import cv2
from flask import Response
from backend.camera_module import generate_camera_frames
from backend.detection_module import generate_detection_frames
from datetime import datetime

app = Flask(__name__)
app.secret_key = "supersecretkey"

# Dummy user for demo
USER = {"admin": "admin123"}

alerts=[]
def save_alert(status,filename):

    now = datetime.now()
    print("ALERT SAVED", status, filename)

    alerts.append({
        "date": now.strftime("%d-%m-%Y"),
        "time": now.strftime("%H:%M:%S"),
        "status": status,
        "image": filename
    })


@app.route("/")
def index():
    if "user" in session:
        return redirect(url_for("home"))
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username in USER and USER[username] == password:
            session["user"] = username
            return redirect(url_for("home"))
        else:
            return render_template("login.html", error="Invalid Credentials")

    return render_template("login.html")

@app.route("/home")
def home():
    if "user" in session:
        return render_template("home.html", user=session["user"])
    return redirect(url_for("login"))

@app.route("/monitor")
def monitor():
    if "user" in session:
        return render_template("monitor.html")
    return redirect(url_for("login"))

@app.route("/alerts")
def alerts_page():
    if "user" in session:
        return render_template("alerts.html", alerts=alerts)
    return redirect(url_for("login"))

@app.route("/dashboard")
def dashboard():
    if "user" in session:
        return render_template("dashboard.html")
    return redirect(url_for("login"))

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))

            
@app.route('/video_feed')
def video_feed():

    return Response(
        generate_camera_frames(save_alert),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )

@app.route('/detection_feed')
def detection_feed():
    return Response(generate_detection_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == "__main__":
    app.run(debug=True)