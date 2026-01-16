from Lexer import Type

class Parser:

    def __init__(self, tokens):
        self.tokens = tokens
        self.i = 0
        self.stack = []

    def current(self):
        return self.tokens[self.i]

    def hasNext(self):
        return self.i < len(self.tokens) and self.current()['type'] != Type.EOF
    
    def consume(self, prod):
        self.stack.append(prod)
        self.i += 1

    def ignore(self):
        self.i += 1

    def aggregate(self):
        right = self.stack.pop()
        ast = self.stack.pop()
        left = self.stack.pop()

        ast['left'] = left
        ast['right'] = right

        self.stack.append(ast)

    def parse(self):
        return self.parseAssignment()
    
    def parseAssignment(self):
        """Parse les affectations (y = ...)"""
        node = self.parseExpression()
        
        if self.hasNext() and self.current()['symbol'] == '=':
            op = self.current()
            self.ignore()
            right = self.parseExpression()
            
            return {
                'type': 'assignment',
                'op': '=',
                'left': node,   
                'right': right 
            }
        
        return node
    
    def parseExpression(self):
        """Parse les additions et soustractions"""
        left = self.parseTerm()
        
        while self.hasNext() and self.current()['symbol'] in ['+', '-']:
            op = self.current()['symbol']
            self.ignore()
            right = self.parseTerm()
            left = {
                'type': 'binop',
                'op': op,
                'left': left,
                'right': right
            }
        
        return left
    
    def parseTerm(self):
        """Parse les multiplications, divisions et modulo"""
        left = self.parsePower()
        
        while self.hasNext() and self.current()['symbol'] in ['*', '/', '%']:
            op = self.current()['symbol']
            self.ignore()
            right = self.parsePower()
            left = {
                'type': 'binop',
                'op': op,
                'left': left,
                'right': right
            }
        
        return left
    
    def parsePower(self):
        """Parse les puissances"""
        left = self.parseUnary()
        
        if self.hasNext() and self.current()['symbol'] == '^':
            op = self.current()['symbol']
            self.ignore()
            right = self.parsePower()  
            return {
                'type': 'binop',
                'op': op,
                'left': left,
                'right': right
            }
        
        return left
    
    def parseUnary(self):
        """Parse les opérateurs unaires (-, +)"""
        if self.hasNext() and self.current()['symbol'] in ['+', '-']:
            op = self.current()['symbol']
            self.ignore()
            operand = self.parseUnary()
            return {
                'type': 'unary',
                'op': op,
                'operand': operand
            }
        
        return self.parsePrimary()
    
    def parsePrimary(self):
        """Parse les éléments de base (nombres, variables, parenthèses)"""
        token = self.current()
        
        if token['type'] == Type.NUMBER:
            self.ignore()
            return {
                'type': 'number',
                'value': float(token['symbol'])
            }
        
        elif token['type'] == Type.IDENT:
            self.ignore()
            return {
                'type': 'variable',
                'name': token['symbol']
            }
        
        elif token['type'] == Type.SYMBOL and token['symbol'] == '(':
            self.ignore() 
            expr = self.parseExpression()
            if self.hasNext() and self.current()['symbol'] == ')':
                self.ignore()
            return expr
        
        else:
            raise Exception(f"Token inattendu: {token}")