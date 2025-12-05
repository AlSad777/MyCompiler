from flask import Flask, request, jsonify
from flask_cors import CORS
from lexer import tokenize
from parser import Parser
from interpreter import Interpreter

app = Flask(__name__)
CORS(app)

@app.route("/run", methods=["POST"])
def run_code():
    data = request.get_json()
    code = data["code"]

    tokens = tokenize(code)
    parser = Parser(tokens)
    ast = parser.assign()

    interpreter = Interpreter()
    output = interpreter.eval(ast)

    return jsonify({"output": f"x = {output}"})

app.run(port=5000)