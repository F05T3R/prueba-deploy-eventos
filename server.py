from flask_app import app
from flask_app.controllers.usuarios import Usuario
from flask_app.controllers.eventos import Evento

if __name__ == "__main__":
    app.run(debug=True)
