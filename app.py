
from flask import Flask, jsonify, request

app = Flask(__name__)

LAB_ID = "7672"


@app.after_request
def identify_lab(response):
    response.headers["X-Lab-ID"] = LAB_ID
    return response


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "api-rest-7672",
        "lab_id": LAB_ID
    }), 200


@app.route("/alunos/<device_id>", methods=["PUT"])
def atualizar_aluno(device_id):
    dados = request.get_json(silent=True)

    if not dados or not dados.get("nome"):
        return jsonify({
            "erro": "Campo obrigatório ausente: nome",
            "device_id": device_id,
            "lab_id": LAB_ID
        }), 400

    return jsonify({
        "mensagem": "Dados recebidos com sucesso",
        "device_id": device_id,
        "nome": dados["nome"],
        "lab_id": LAB_ID
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

