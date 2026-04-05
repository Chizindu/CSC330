from Flask import Flask
app = Flask(name)

@app.route('/')
def greeting():
return(hello)
