from flask import Flask, render_template, request, redirect
import requests
import psycopg2

API_KEY = 'live_YzjM1PfRqQdbIQ5ZOO5DFqRX4Iz9uvjlVxwrq7s8Nv1ULBQ9AxSC3OWJkAlT95Ad'
BASE_URL = 'https://api.thecatapi.com/v1/images/search'

app = Flask(__name__)
def ligar_banco():
    banco = psycopg2.connect(
        host="localhost",
        dbname="CatAPI",
        user="postgres",
        password="senai",
        port="5432"
    )
    return banco




@app.route('/')
def home():  # put application's code here
    return render_template('index.html', Titulo= "API imagens")

@app.route("/cadastro")
def cadastro():
    acesso = {'x-api-key': API_KEY}
    solicitacao = requests.get(BASE_URL, headers=acesso)
    dados = solicitacao.json()
    imagemdogato = dados[0]['url']
    return render_template('cadastro.html', Titulo= "API Imagens - cadastro")

@app.route("/galeria")
def galeria():
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute('''SELECT * FROM imagemgato''')
    dados = cursor.fetchall()
    banco.close()
    return render_template('galeria.html',
                           Titulo= "API Imagens - galeria", imagens = dados)

@app.route("/criar", methods=["POST"])
def criar():
    descricao = request.form['descricao']
    url = request.form['url']
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute('''INSERT INTO imagemgato
                     (descricao, url) VALUES (%s, %s)''',
                   (descricao, url))
    banco.commit()
    banco.close()
    return redirect('/galeria')
@app.route('/excluir/<int:id>')
def excluir(id):
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute('''DELETE FROM imagemgato WHERE id = %s''', (id,))
    banco.commit()
    banco.close()
    return redirect('/galeria')


if __name__ == '__main__':
    app.run()
