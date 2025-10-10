from flask import Flask, render_template, request
from markupsafe import escape

app = Flask(__name__)

#Rotas (endpoints)

@app.route('/') # Rota quando for acessado "/"
def ola_mundo():
    return '<p>Olá, Mundo!</p>' 

@app.route('/ola') # Rota quando for acessado "/ola"
def ola():
    nome = request.args.get('nome', 'Flask') # Pega o parâmetro 'nome' da URL, se não existir, usa 'Usuário'
    return f'<p>Olá, {escape(nome)}!</p>' 

@app.route('/usuario/<nome>') # Rota com parâmetro dinâmico'
def mostrarUsuario(nome):
    return f'Usuário: {escape(nome)}'

@app.route('/produto/<id>') # Rota com parâmetro dinâmico
def mostrarProduto(id):
    return f'Produto: {escape(id)}' 

@app.route('/soma/<int:num1>/<int:num2>') # Rota com dois parâmetros dinâmicos
def somar(num1, num2):
    return f'Soma: {escape(num1 + num2)}' 

@app.route('/agenda') # Rota quando for acessado "/agenda"
def mostrarAgenda():
    return render_template('agenda.html', title = "Agenda Python") # Renderiza o template 'agenda.html'

@app.route('/multiplos/<int:x>/<int:y>') # Rota com dois parâmetros dinâmicos
def multiplos(x, y):
    return ([ i for i in range(x, y) if i % x == 0]) # Retorna os múltiplos de x entre x e y

@app.route('/pares/<int:x>/<int:y>')
def pares(inicio, fim):
    return ([ i for i in range(inicio, fim) if i % 2 == 0]) # Retorna os números pares entre x e y

@app.route('/fatorial/<int:n>')
def fatorial(n):
        resultado = 1
        for i in range(1, n + 1):
            resultado *= i
        return f'Fatorial de {escape(n)} é {escape(resultado)}'


@app.route("/primos/<int:limite>")
def encontrar_primos(limite):
    if limite < 2:
        return "Não existem números primos até o limite fornecido."

    numeros_primos = []
    for num in range(2, limite + 1):
        primo = True
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                primo = False
                break
        
        if primo:
            numeros_primos.append(num)

    primos_string = [str(p) for p in numeros_primos]
    resultado = ", ".join(primos_string)
    return f"Os números primos existentes até {escape(limite)} são: {escape(resultado)}"