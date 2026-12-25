# from flask import Flask

# data=Flask(__name__)
# @data.route('/') # by default 120.45.567
# def demo():
#     return "this is home page"
# if __name__=="__main__":
#     data.run()

from flask import Flask,render_template
from database import db_get_connection
data=Flask(__name__)

@data.route('/')
def homepage():
    return "HELLO this is home page"
@data.route('/about')
def about():
    return render_template("about.html")
@data.route('/home')
def home():
    return render_template("index.html")
if __name__=="__main__":
    data.run()