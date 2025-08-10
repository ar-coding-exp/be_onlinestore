from flask import flask 

app = Flask(__name__)

@app get("/")
def home():
    return "Hello world from the flask server!"

@app get("/test")
def test():
    return "This is a test page" 

@app get("/api/version")
def version():
    return json.dumps("1.0")