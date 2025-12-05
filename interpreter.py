from lexer import tokenize
from parser import Parser, Number, BinOp, Assign

class Interpreter:
    def eval(self, node):
        if isinstance(node, Number):
            return node.value

        if isinstance(node, BinOp):
            left = self.eval(node.left)
            right = self.eval(node.right)

            if node.op == 'PLUS':
                return left + right
            elif node.op == 'MINUS':
                return left - right

        if isinstance(node, Assign):
            value = self.eval(node.expr)
            print(f"{node.name} = {value}")
            return value

# للتجربة
code = "x = 5 + 3;"
tokens = tokenize(code)
parser = Parser(tokens)
ast = parser.assign()

interpreter = Interpreter()
interpreter.eval(ast)