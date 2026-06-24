from flask import Flask, request, jsonify
from flask_cors import CORS
from pyswip import Prolog

app = Flask(__name__)
# Habilita CORS para permitir integração com diferentes origens (ex: Localhost/Web)
CORS(app)

# Instanciação do motor Prolog e carregamento da base de conhecimento
prolog = Prolog()
prolog.consult("diagnostico.pl")

@app.route('/diagnosticar', methods=['POST'])
def diagnostico_api():
    """
    Endpoint de triagem clínica.
    Espera um JSON: {"sintomas": ["sintoma1", "sintoma2"]}
    """
    data = request.get_json()
    sintomas = data.get('sintomas', [])

    # Validação de integridade do input
    if not isinstance(sintomas, list):
        return jsonify({"error": "Formato inválido. Envie uma lista de sintomas."}), 400

    # Serialização para sintaxe Prolog [s1, s2, ...]
    sintomas_prolog = "[" + ", ".join([f"'{s}'" for s in sintomas]) + "]"
    query = f"diagnosticar({sintomas_prolog}, Diagnostico)"

    try:
        # Execução da inferência lógica
        resultado = list(prolog.query(query))
        
        # Extração e tratamento do diagnóstico retornado
        diag = resultado[0]["Diagnostico"] if resultado else "Nenhum diagnóstico identificado."
        return jsonify({"diagnostico": diag})
        
    except Exception as e:
        # Registro de erro interno para depuração
        return jsonify({"error": f"Erro crítico na inferência: {str(e)}"}), 500

if __name__ == '__main__':
    # Execução do servidor Flask
    app.run(debug=True, port=5000)