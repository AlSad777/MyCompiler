from lexer import tokenize

class ASTNode:
    pass

class Number(ASTNode):
    def __init__(self, value):
        self.value = value

class BinOp(ASTNode):
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right

class Assign(ASTNode):
    def __init__(self, name, expr):
        self.name = name
        self.expr = expr

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def eat(self, type_):
        token = self.tokens[self.pos]
        if token.type == type_:
            self.pos += 1
            return token
        else:
            raise Exception(f"Expected {type_}, got {token.type}")

    def factor(self):
        token = self.tokens[self.pos]
        if token.type == 'NUMBER':
            self.eat('NUMBER')
            return Number(int(token.value))

    def expr(self):
        left = self.factor()

        while self.pos < len(self.tokens) and self.tokens[self.pos].type in ('PLUS', 'MINUS'):
            op = self.tokens[self.pos]
            if op.type == 'PLUS':
                self.eat('PLUS')
            elif op.type == 'MINUS':
                self.eat('MINUS')

            right = self.factor()
            left = BinOp(left, op.type, right)

        return left

    def assign(self):
        name = self.eat('ID')
        self.eat('ASSIGN')
        expression = self.expr()
        self.eat('SEMICOLON')
        return Assign(name.value, expression)

def print_ast(node, indent=0):
    prefix = " " * indent
    if isinstance(node, Number):
        print(prefix + f"Number({node.value})")
    elif isinstance(node, BinOp):
        print(prefix + f"BinOp({node.op})")
        print_ast(node.left, indent + 2)
        print_ast(node.right, indent + 2)
    elif isinstance(node, Assign):
        print(prefix + f"Assign({node.name})")
        print_ast(node.expr, indent + 2)

code = "x = 5 + 3;"
tokens = tokenize(code)
parser = Parser(tokens)
ast = parser.assign()

print_ast(ast)