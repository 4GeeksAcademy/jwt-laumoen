from flask import Flask, request, jsonify
from flask_jwt_extended import JWTManager, create_access_token, jwt_required
from flask_cors import CORS

app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = "super-secret"  # Cambiar por algo más seguro
jwt = JWTManager(app)
CORS(app)

# "Base de datos" temporal en memoria
users = {}

@app.route("/signup", methods=["POST"])
def signup():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")
    if username in users:
        return jsonify(message="Usuario ya existe"), 400
    users[username] = password
    return jsonify(message="Usuario registrado exitosamente"), 201

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")
    if users.get(username) != password:
        return jsonify(message="Usuario o contraseña incorrecta"), 401
    access_token = create_access_token(identity=username)
    return jsonify(access_token=access_token)

@app.route("/private", methods=["GET"])
@jwt_required()
def private():
    return jsonify(message="Acceso a la página privada concedido")

if __name__ == "__main__":
    app.run(debug=True)