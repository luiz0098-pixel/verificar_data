from flask import Flask, render_template, jsonify
from datetime import datetime
from dateutil.relativedelta import relativedelta

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Hello World!</h1>"


@app.route("/maior_menor/<n1>/<n2>")
# atividade 3
# @app.route("/data/<data_entrando>")
def maior_menor(n1, n2):
    # logica if
    n1 = int(n1)
    n2 = int(n2)
    if n1 > n2:
        return f'N1{n1} é maior que N2{n2}'


    else:
        return f'N2{n2} é maior que N1{n1}'


@app.route("/verificar_data/<data_entrada>")
def verificar_data(data_entrada):
    data_convertida = datetime.strptime(data_entrada, '%d-%m-%Y')
    agora_now = datetime.now()
    agora_today = datetime.today()
    if data_convertida.date() > agora_today.date():
        var_situacao = f'Futuro {data_convertida.date()}'
    elif data_convertida.date() < agora_now.date():
        var_situacao = f'Passado {data_convertida.date()}'
    else:
        var_situacao = f'Presente {data_convertida.date()}'
    print(f'today: {agora_today} x {agora_now}')
    print(f'data_tipo:{data_convertida.date()}')
    print(f'data_tipo:{data_convertida.date() == agora_today.date()}')

    dia = (data_convertida - agora_now).days
    ano = data_convertida.year - agora_today.year
    mes = ((data_convertida.month - agora_today.month)+(12 * ano))

    print(f'teste_dia:{dia}')
    print(f'teste_mes:{mes}')
    print(f'teste_anos:{ano}')

    dados = {
        "situacao": var_situacao,
        "dias_difereca": int(dia),
        "meses_diferenca": abs(mes),
        "anos_diferenca": ano,
    }

    return jsonify(dados),200



    return f'{var_situacao}, falta qtd dia, mes e ano'



@app.route('/validade')
def validade():
    prazo = 12
    meses = datetime.today() + relativedelta(months=prazo)
    anos = ''  # years=
    semanas = ''  # weeks=
    dias = ''  # days=

    return (f'"antes" - {datetime.today().strftime("%Y-%m-%d")},'
            f'"dias"- {dias} '
            f'"semanas"- {semanas}, '
            f'"meses"- {meses}, '
            f'"anos"- {anos}, '
            )

if __name__ == "__main__":
    app.run(debug=True, port=5003)
