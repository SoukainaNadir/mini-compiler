from pprint import pprint
import matplotlib.pyplot as plt
import numpy as np

from Lexer import Lexer
from Parser import Parser
from Interpreter import Interpreter

lexer = Lexer('y = x^3+x^2*(1+2)')
tokens = lexer.parse()

pprint(tokens)

parser = Parser(tokens)
ast = parser.parse()

pprint(ast)

x = np.arange(-10, 10, 0.1)
y = Interpreter.exec(ast, x)

fig, ax = plt.subplots()
ax.plot(x, y)
ax.set_xlim(-6,5)
ax.set_ylim(-10,50)

plt.show()