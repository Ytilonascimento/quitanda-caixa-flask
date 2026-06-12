from flask import Flask, render_template_string, request

app = Flask(__name__)

# Produtos da quitanda
produtos = {
    "Banana": 3.00,
    "Maçã": 4.50,
    "Laranja": 2.80,
    "Tomate": 5.20,
    "Alface": 2.00
}

@app.route("/", methods=["GET", "POST"])
def index():
    total = 0
    resumo = []
    troco = None
    valor_recebido = None

    if request.method == "POST":
        for produto, preco in produtos.items():
            qtd = int(request.form.get(produto, 0))
            if qtd > 0:
                subtotal = qtd * preco
                resumo.append({"produto": produto, "qtd": qtd, "preco": preco, "subtotal": subtotal})
                total += subtotal

        valor_recebido = float(request.form.get("valor_recebido", 0))
        if valor_recebido > 0:
            troco = valor_recebido - total

    return render_template_string("""
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <title>Sistema de Caixa - Quitanda</title>
        <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    </head>
    <body class="bg-light">
        <div class="container mt-5">
            <h1 class="mb-4 text-success"><i class="fa-solid fa-cash-register"></i> Sistema de Caixa - Quitanda</h1>
            <form method="post" class="card p-4 shadow-sm">
                <h4 class="mb-3"><i class="fa-solid fa-apple-whole"></i> Produtos</h4>
                {% for produto, preco in produtos.items() %}
                    <div class="mb-3">
                        <label class="form-label">{{produto}} (R${{ "%.2f"|format(preco) }}/kg)</label>
                        <input type="number" class="form-control" name="{{produto}}" min="0" placeholder="Quantidade">
                    </div>
                {% endfor %}
                <h4 class="mt-4"><i class="fa-solid fa-money-bill"></i> Pagamento</h4>
                <div class="mb-3">
                    <label class="form-label">Valor recebido (R$)</label>
                    <input type="number" step="0.01" class="form-control" name="valor_recebido" placeholder="Digite o valor recebido">
                </div>
                <button type="submit" class="btn btn-success"><i class="fa-solid fa-check"></i> Finalizar Compra</button>
            </form>

            {% if resumo %}
            <div class="card mt-4 p-4 shadow-sm">
                <h4><i class="fa-solid fa-list"></i> Resumo da compra</h4>
                <ul class="list-group">
                    {% for item in resumo %}
                        <li class="list-group-item">
                            <i class="fa-solid fa-box"></i> {{item.qtd}} x {{item.produto}} 
                            <span class="float-end">R${{ "%.2f"|format(item.subtotal) }}</span>
                        </li>
                    {% endfor %}
                </ul>
                <h5 class="mt-3 text-primary"><i class="fa-solid fa-calculator"></i> Total: R${{ "%.2f"|format(total) }}</h5>
                {% if valor_recebido %}
                    <h5 class="mt-2 text-info"><i class="fa-solid fa-hand-holding-dollar"></i> Valor recebido: R${{ "%.2f"|format(valor_recebido) }}</h5>
                {% endif %}
                {% if troco is not none %}
                    <h5 class="mt-2 text-warning"><i class="fa-solid fa-coins"></i> Troco: R${{ "%.2f"|format(troco) }}</h5>
                {% endif %}
            </div>
            {% endif %}
        </div>
    </body>
    </html>
    """, produtos=produtos, resumo=resumo, total=total, valor_recebido=valor_recebido, troco=troco)

if __name__ == "__main__":
    app.run(debug=True)
