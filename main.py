from flask import Flask
from flask import jsonify

app = Flask(__name__)

@app.route('/', methods=['GET'])
def hello_word():
    dados = {"mensagem": "Oi, Mundo!",
             "status": "sucesso!"
             }
    return jsonify(dados)

if __name__ == '__main__':
    app.run()