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
        result = self.parseEquation()  
        return result
    
    def parseEquation(self): 
        self.parseExpression()
        
        if self.hasNext() and self.current()['symbol'] == '=':
            op = self.current()['symbol']
            self.consume({'type': 'equation', 'op': op}) 
            self.parseExpression()
            self.aggregate()
        
        return self.stack.pop()
    
    def parseExpression(self):
        self.parseTerm()
        
        while self.hasNext() and self.current()['symbol'] in ['+', '-']:
            op = self.current()['symbol']
            self.consume({'type': 'binop', 'op': op})
            self.parseTerm()
            self.aggregate()
    
    def parseTerm(self):
        self.parsePower()
        
        while self.hasNext() and self.current()['symbol'] in ['*', '/', '%']:
            op = self.current()['symbol']
            self.consume({'type': 'binop', 'op': op})
            self.parsePower()
            self.aggregate()
    
    def parsePower(self):
        self.parseUnary()
        
        if self.hasNext() and self.current()['symbol'] == '^':
            op = self.current()['symbol']
            self.consume({'type': 'binop', 'op': op})
            self.parsePower()
            self.aggregate()
    
    def parseUnary(self):
        if self.hasNext() and self.current()['symbol'] in ['+', '-']:
            op = self.current()['symbol']
            self.consume({'type': 'unary', 'op': op})
            self.parseUnary()
            
            operand = self.stack.pop()
            unary_node = self.stack.pop()
            unary_node['operand'] = operand
            self.stack.append(unary_node)
        else:
            self.parsePrimary()
    
    def parsePrimary(self):
        token = self.current()
        
        if token['type'] == Type.NUMBER:
            self.stack.append({
                'type': 'number',
                'value': float(token['symbol'])
            })
            self.ignore()
        
        elif token['type'] == Type.IDENT:
            self.stack.append({
                'type': 'variable',
                'name': token['symbol']
            })
            self.ignore()
        
        elif token['type'] == Type.SYMBOL and token['symbol'] == '(':
            self.ignore() 
            self.parseExpression()
            if self.hasNext() and self.current()['symbol'] == ')':
                self.ignore()
        
        else:
            raise Exception(f"Token inattendu: {token}")