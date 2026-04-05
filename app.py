from flask import Flask, render_template
import random
import requests
import json
import sys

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

@app.route('/add/<int:num1>/<int:num2>')
def add(num1,num2):
    addition=num1+num2
    return(str(addition))

@app.route('/weather/<city>')
def weather(city):
    payload = {'APPID': '5e5f3957c0eb5b16edea60c5297b5fe4', 'q':city}
    URL = 'http://api.openweathermap.org/data/2.5/weather'
    response = requests.get(URL, params = payload)
    if response.status_code == 200:
        print(" success!", file=sys.stdout)
    elif response.status_code == 400:
        print ("failure", file=sys.stdout)

    response_json = response.json()
    formatted_response = json.dumps(response_json, indent = 2)
    print (formatted_response, file=sys.stdout)
    temp = response_json['main']['temp']
    message = 'Current temperature in {} is {:0.2f} Celsius'

    return message.format(city, temp -273)

def read_temps():
    city_temps = {}
    cities = ['San Diego','New York', 'Miami', 'Las Vegas', 'Chicago','Charleston','Bozeman','Seattle','Denver']
    URL = 'http://api.openweathermap.org/data/2.5/weather'
    for city in cities:
        
        payload = {'APPID':'5e5f3957c0eb5b16edea60c5297b5fe4','q':city}
        response = requests.get(URL,params = payload)
        if response.status_code ==200:
            print("success!", file = sys.stdout)
        elif response.status_code == 400:
            print("failure",file = sys.stdout)
        response_json = response.json()
        temperature = response_json['main']['temp']
        city_temps[city]= (int((temperature-273)*1.8+32))
    return city_temps

@app.route('/show_temps')
def show_temps ():
    city_temps = read_temps()
    return render_template('show_temps.html',city_temps = city_temps)

@app.route('/plot_temps')
def plot_temps():
    city_temps = read_temps()
    cities = list(city_temps.keys())
    temps = list(city_temps.values())
    print(cities, file=sys.stdout)
    print(temps, file=sys.stdout)
    return render_template('plot_temps.html', cities=cities, temps=temps)

    
