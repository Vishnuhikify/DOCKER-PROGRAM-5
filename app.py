from flask import Flask
app=Flask(__name__)

@app.route("/")
def home():
    return "Hello from docker-1bg24cs183"

app.run(host="0.0.0.0",port=8080)