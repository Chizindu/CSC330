from flask import Flask, render_template
import random

app = Flask(__name__)

@app.route('/fruits')
def some_fruits():
    fruits = ['apple','banana','kiwi','orange', 'dragon']
 
    return render_template('fruits.html', fruits = fruits)

@app.route('/red')
def red():
    return render_template('red.html')

@app.route('/green/<name>')
def green(name):

    return render_template('green.html', name = name)
    
    
  
