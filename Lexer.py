from StringBuilder import StringBuilder
from enum import Enum

class Type(Enum):
    SYMBOL = 1
    NUMBER = 2
    IDENT = 3
    EOF = 4

class Lexer:
    
    def __init__(self, src):
        self.src = src
        self.i = 0
        self.sb = StringBuilder()
        self.tokens = []

    def current(self):
        return self.src[self.i]

    def consume(self):
        self.sb.append(self.current())
        self.i += 1

    def ignore(self):
        self.sb.clear()
        self.i += 1

    def hasNext(self):
        return self.i < len(self.src)
    
    def createToken(self, type):
        self.tokens.append({'symbol': str(self.sb), 
                            'type': type})
        self.sb.clear()

    def isDigit(self, c):
        return c >= '0' and c <= '9'
        
    def isAlpha(self, c):
        return (c >= 'a' and c <= 'z') or (c >= 'A' and c <= 'Z')
    
    def isAlphaNum(self, c):
        return self.isAlpha(c) or self.isDigit(c)
    
    def isSpace(self, c):
        return c in [' ', '\t', '\n', '\r']
    
    
    def parse(self):
        
        while self.hasNext():
            c = self.current()
            
            if self.isSpace(c):
                self.ignore()
            
            elif self.isDigit(c):
                self.consume()
                while self.hasNext() and self.isDigit(self.current()):
                    self.consume()
                
                if self.hasNext() and self.current() == '.':
                    self.consume()
                    while self.hasNext() and self.isDigit(self.current()):
                        self.consume()
                
                self.createToken(Type.NUMBER)
            
            elif self.isAlpha(c):
                self.consume()
                while self.hasNext() and self.isAlphaNum(self.current()):
                    self.consume()
                
                self.createToken(Type.IDENT)
            
            elif c in ['+', '-', '*', '/', '%', '^', '=', '(', ')']:
                self.consume()
                self.createToken(Type.SYMBOL)
            
            else:
                self.ignore()
        
        self.tokens.append({'symbol': 'EOF', 'type': Type.EOF})
        
        return self.tokens






