from flask import Flask, render_template_string
import requests
import datetime
import os

app = Flask(__name__)

# --- LISTA DE SITES A MONITORAR ---
sites = [
    "https://representacao.ruraltotal.com.br",
    "https://www.eventos.frontboxmkt.com",
    "https://www.primeza.agr.br",
    "https://www.vocacionalsenacgo.com.br",
    "https://www.treinamentosci.com.br",
    "https://www.nucleorefrigeracao.com.br",
    "https://buenovans.com.br/",
    "https://agro.rowanmarketing.com.br",
    "https://www.gracedallarmiclinic.com.br",
    "https://www.encontrodecomitivas.com.br",
    "https://www.pulverizan.com.br",
    "https://www.frontboxmkt.com",
    "https://www.centerpharmanossarede.com.br",
    "https://www.lubyconsultoria.com.br",
    "https://b2b.rowanmarketing.com.br",
    "https://distribuidor.rowanmarketing.com.br",
    "https://www.giralead.com.br",
    "https://www.drogariasnossarede.com.br",
    "https://www.fazendacachoeiradotaquaral.com.br",
    "https://www.provemix.com.br",
    "https://www.rowanmarketing.com.br",
    "https://www.distribuidorabrasilmed.com.br",
    "https://www.riostur.com",
    "https://www.cristienepereiracouto.com.br",
    "https://www.fabianoferrariadvogado.com.br",
    "https://www.nutrepampa.com.br",
    "https://www.liberali.com.br",
    "https://www.jmempilhadeira.com.br",
    "https://jmpaletes.com.br",
    "https://jmagropecuaria.com.br",
    "https://csj.ind.br/",
    "https://agrocampeira.com.br/",
    "https://soadubo.com.br/",
    "https://vedapress.com.br/",
    "https://edemagrominerais.com.br",
]

# --- FUNÇÃO DE TESTE ---
def testar_sites():
    resultados = []
    for site in sites:
        try:
            r = requests.get(site, timeout=6)
            if r.status_code == 200:
                status = "✅ Online"
                cor = "green"
            else:
                status = f"⚠️ Erro {r.status_code}"
                cor = "orange"
        except requests.exceptions.Timeout:
            status = "⏱️ Timeout"
            cor = "orange"
        except Exception:
            status = "❌ Fora do ar"
            cor = "red"
        resultados.append({"site": site, "status": status, "cor": cor})
    return resultados


# --- PÁGINA PRINCIPAL ---
@app.route("/")
def index():
    resultados = testar_sites()
    agora = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    html = """
    <!DOCTYPE html>
    <html lang="pt-br">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Monitor de Sites WebRowan</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background-color: #f4f6f8;
                color: #333;
                text-align: center;
                padding: 30px;
            }
            h1 {
                color: #222;
                margin-bottom: 10px;
            }
            table {
                margin: 0 auto;
                border-collapse: collapse;
                width: 85%;
                background: white;
                border-radius: 8px;
                box-shadow: 0 0 10px rgba(0,0,0,0.1);
            }
            th, td {
                padding: 12px 15px;
                border-bottom: 1px solid #eee;
                word-break: break-word;
            }
            th {
                background-color: #007bff;
                color: white;
                text-transform: uppercase;
                letter-spacing: 0.03em;
            }
            tr:hover {
                background-color: #f1f1f1;
            }
            .status {
                font-weight: bold;
            }
            .green { color: #28a745; }
            .red { color: #dc3545; }
            .orange { color: #ff9800; }
            .footer {
                margin-top: 25px;
                color: #777;
                font-size: 0.9em;
            }
            button {
                background-color: #007bff;
                color: white;
                padding: 10px 20px;
                border: none;
                border-radius: 5px;
                cursor: pointer;
                font-size: 1em;
                margin-bottom: 20px;
            }
            button:hover {
                background-color: #0056b3;
            }
        </style>
    </head>
    <body>
        <h1>🌐 Monitor de Sites WebRowan</h1>
        <p>Última verificação: {{ agora }}</p>
        <button onclick="window.location.reload()">🔄 Atualizar agora</button>

        <table>
            <tr>
                <th>Site</th>
                <th>Status</th>
            </tr>
            {% for r in resultados %}
            <tr>
                <td>{{ r.site }}</td>
                <td class="status {{ r.cor }}">{{ r.status }}</td>
            </tr>
            {% endfor %}
        </table>

        <div class="footer">
            Monitor ativo em tempo real 💻 – Atualizado automaticamente pelo servidor Python (Render)
        </div>
    </body>
    </html>
    """

    return render_template_string(html, resultados=resultados, agora=agora)


# --- EXECUÇÃO ---
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
