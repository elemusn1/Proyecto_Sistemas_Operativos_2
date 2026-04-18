from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

# Configuración usando las variables de entorno que definimos en el .env
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Modelo de la tabla (Refleja lo que hicimos en init.sql)
class Punto(db.Model):
    __tablename__ = 'puntos'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.Text)
    categoria = db.Column(db.String(50))
    # Para simplificar, manejaremos lat/lng como texto o floats en la API
    # aunque en DB sea un objeto POINT.

@app.route('/puntos', methods=['GET'])
def get_puntos():
    puntos = Punto.query.all()
    resultado = []
    for p in puntos:
        resultado.append({
            "id": p.id,
            "nombre": p.nombre,
            "descripcion": p.descripcion,
            "categoria": p.categoria
        })
    return jsonify(resultado)

@app.route('/puntos', methods=['POST'])
def add_punto():
    data = request.json
    nuevo_punto = Punto(
        nombre=data['nombre'],
        descripcion=data.get('descripcion'),
        categoria=data['categoria']
    )
    db.session.add(nuevo_punto)
    db.session.commit()
    return jsonify({"message": "Punto registrado con éxito"}), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)