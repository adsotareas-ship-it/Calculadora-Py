from flask import Flask, render_template, request, jsonify
import math
import json

app = Flask(__name__)

class CalculadoraCientifica:
    @staticmethod
    def calcular(expresion):
        try:
            # Crear un entorno seguro para eval
            entorno = {
                'math': math,
                'sin': math.sin,
                'cos': math.cos,
                'tan': math.tan,
                'sqrt': math.sqrt,
                'log': math.log10,  # log base 10
                'ln': math.log,      # log natural
                'exp': math.exp,
                'factorial': math.factorial,
                'pi': math.pi,
                'e': math.e
            }
            
            # Reemplazar notaciones
            expresion = expresion.replace('^', '**')
            
            # Evaluar la expresión
            resultado = eval(expresion, {"__builtins__": {}}, entorno)
            
            return {
                'exito': True,
                'resultado': resultado
            }
        except Exception as e:
            return {
                'exito': False,
                'error': str(e)
            }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calcular', methods=['POST'])
def calcular():
    datos = request.get_json()
    expresion = datos.get('expresion', '')
    
    resultado = CalculadoraCientifica.calcular(expresion)
    return jsonify(resultado)

if __name__ == '__main__':
    app.run(debug=True)