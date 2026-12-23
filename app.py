from flask import Flask
app=Flask(__name__)
@app.route("/")
def home():
  return "<h1>welcome students!build container:v1.0<h1>"
app.run(host="0.0.0.0",port=5000)
