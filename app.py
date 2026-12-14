from flask import Flask

app = Flask(__name__)

@app.route("/")
def hola_mundo():
    return "<h1>Hola Mundo | DevOps con GitHub, Docker y Render - Despliegue automático</h1>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)