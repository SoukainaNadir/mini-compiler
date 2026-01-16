import numpy as np

class Interpreter:

    @staticmethod
    def exec(node, x):

        
        if node['type'] == 'assignment':
            return Interpreter.exec(node['right'], x)
        
        elif node['type'] == 'binop':
            left = Interpreter.exec(node['left'], x)
            right = Interpreter.exec(node['right'], x)
            
            op = node['op']
            
            if op == '+':
                return left + right
            elif op == '-':
                return left - right
            elif op == '*':
                return left * right
            elif op == '/':
                return left / right
            elif op == '%':
                return left % right
            elif op == '^':
                return np.power(left, right)
            else:
                raise Exception(f"Opérateur binaire inconnu: {op}")
        
        elif node['type'] == 'unary':
            operand = Interpreter.exec(node['operand'], x)
            
            if node['op'] == '-':
                return -operand
            elif node['op'] == '+':
                return operand
            else:
                raise Exception(f"Opérateur unaire inconnu: {node['op']}")
        
        elif node['type'] == 'number':
            if isinstance(x, np.ndarray):
                return np.full_like(x, node['value'])
            else:
                return node['value']
        
        elif node['type'] == 'variable':
            if node['name'] == 'x':
                return x
            else:
                raise Exception(f"Variable inconnue: {node['name']}")
        
        else:
            raise Exception(f"Type de nœud inconnu: {node['type']}")
        
    pass
