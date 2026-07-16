#Importando os frameworks e bibliotecas necessárias.
from flask import Flask, request, jsonify
from flask_cors import CORS
from sklearn.linear_model import LinearRegression
import pandas as pd
from supabase import create_client
from dotenv import load_dotenv
import os

load_dotenv()

tabela = create_client(
    os.getenv("url-sb"),
    os.getenv("key-sb")
)

app = Flask(__name__)
CORS(app)

#Leitura do dataset
df = pd.read_csv("dataset_carros_usados_2.csv")

#Separando os dados de treinamento
X = df[["ano","quilometragem","motor","num_revisoes"]]
y = df["preco"]

#Treinando o modelo
modelo = LinearRegression()
modelo.fit(X,y)

#Criando os métodos e rotas
@app.route("/",methods=["GET"])
def inicio():
    return jsonify({
        "Resposta": "API: Online."
        })

@app.route("/prever",methods=["POST"])
def prever():
    try:
        dados = request.get_json()
        carro = pd.DataFrame({
            "ano": [dados["ano"]],
            "quilometragem": [dados["quilometragem"]],
            "motor":[dados["motor"]],
            "num_revisoes":[dados["num_revisoes"]]
        })
        preco = modelo.predict(carro)[0]
        preco_f = round(float(preco),2)
        ####Bando de Dados####
        registros = {
            "ano": dados["ano"],
            "quilometragem": dados["quilometragem"],
            "motor": dados["quilometragem"],
            "num_revisoes": dados["num_revisoes"],
            "preco": preco_f
        }
        tabela.table("hist_previsoes").insert(registros).execute()

        return jsonify({
            "preco": preco_f
        })
    except Exception as erro:
        return jsonify({"erro":str(erro)})

#Iniciar a API
if __name__ == '__main__':
    app.run(port=8000, host="0.0.0.0", debug=True)