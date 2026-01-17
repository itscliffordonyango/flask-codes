from flask import Flask
import requests


app = Flask (__name__)

@app.route('/')
def home():
    return "Welcome to the Home Page!"

app.run(host="0.0.0.0", port=5000)