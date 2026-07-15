# Análise de Dados com Python + IA

Este projeto consiste em uma aplicação de aprendizado de máquina desenvolvida como parte de um curso de **Análise de Dados**. O objetivo é prever o valor de mercado de veículos usados com base em um conjunto de dados históricos, utilizando técnicas de processamento de dados e modelagem preditiva.

---

## 🚀 Tecnologias Utilizadas

O projeto foi construído utilizando um ecossistema robusto de ciência de dados e desenvolvimento web:

* **Linguagem:** Python 3.x
* **Web Framework:** Flask
* **Ciência de Dados:** Pandas, Scikit-learn
* **Deploy:** Render (API) e Lovable (Frontend)

---

## 📁 Estrutura do Projeto

```text
├── app.py                      # Aplicação Flask e lógica de predição
├── dataset_carros_usados_2.csv # Base de dados utilizada para treinamento
├── requirements.txt            # Dependências do projeto
└── README.md                   # Documentação do projeto

```

---

## 🛠️ Instalação e Configuração

Para rodar este projeto localmente, siga os passos abaixo:

1. **Clone o repositório:**
```bash
git clone https://github.com/seu-usuario/nome-do-repositorio.git
cd nome-do-repositorio

```


2. **Crie um ambiente virtual (recomendado):**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

```


3. **Instale as dependências:**
```bash
pip install -r requirements.txt

```



---

## 💻 Como Rodar

Após a instalação, execute a aplicação com o comando:

```bash
python app.py

```

A API estará disponível localmente em `[http://127.0.0.1:5000](http://127.0.0.1:5000)`.

---

## 📊 Documentação da API

A API expõe um endpoint principal para realizar previsões de preço baseadas nas características do veículo:

### `POST /predict`

Recebe um JSON com os atributos do carro e retorna o preço estimado.

**Exemplo de Request:**

```json
{
    "ano": 2006,
    "quilometragem": 215000,
    "motor":1.0,
    "num_revisoes": 3
}

```

**Exemplo de Response:**

```json
{
  "preco_estimado": 85500.00
}

```

* **API:** [Acessar API](https://analise-dados-senai-2.onrender.com/)
* **Interface:** [Frontend (Garage Guesser)](https://garage-guesser-api.lovable.app)

---

## 📈 Dataset

O arquivo `dataset_carros_usados_2.csv` contém registros históricos de transações de veículos. As colunas incluem características como ano de fabricação, marca, modelo, quilometragem e o valor final de venda, servindo como base para o treinamento do modelo de Regressão Linear aplicado.

---

## 🎓 Autor e Créditos

Projeto desenvolvido como parte do currículo do curso de **Análise de Dados**.
Aluno: Jorge Carneiro
Professor: Luiz Platini

---

## 📄 Licença

Este projeto está licenciado sob a licença **MIT**. Sinta-se à vontade para utilizar, modificar e distribuir o código conforme necessário.

---

*Desenvolvido com foco em boas práticas de engenharia de dados e machine learning.*