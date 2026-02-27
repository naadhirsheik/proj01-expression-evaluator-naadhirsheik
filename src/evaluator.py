"""
Project 1: Expression Evaluator - Evaluator
Evaluate AST to produce a result.
"""
import math
import json
from typing import Dict, List, Optional
from src.parser import parse, ASTNode, NumberNode, VariableNode, BinaryOpNode, UnaryOpNode, FunctionCallNode

# Load variant for required functions
def load_variant():
    try:
        with open('variant.json') as f:
            return json.load(f)
    except:
        return {'required_functions': ['sqrt', 'abs']}

VARIANT = load_variant()

# Built-in functions
FUNCTIONS = {
    'sqrt': math.sqrt,
    'abs': abs,
    'sin': math.sin,
    'cos': math.cos,
    'tan': math.tan,
    'log': math.log,
    'exp': math.exp,
    'floor': math.floor,
    'ceil': math.ceil,
}

def evaluate(expression: str, env: Optional[Dict[str, float]] = None) -> float:
    """
    Evaluate a mathematical expression.
    
    Args:
        expression: Expression string
        env: Variable bindings (e.g., {"x": 5, "y": 10})
    
    Returns:
        Evaluation result as float
    
    Raises:
        ValueError: For undefined variables
        SyntaxError: For invalid expressions
    """
    if env is None:
        env = {}
    
    ast = parse(expression)
    return eval_node(ast, env)

def eval_node(node: ASTNode, env: Dict[str, float]) -> float:
    """Recursively evaluate an AST node."""
    # YOUR CODE HERE
    if isinstance(node, NumberNode):
        return node.value
    elif isinstance(node, VariableNode):
        if node.name in env:
            return env[node.name]
        else:
            raise ValueError(f"Undefined variable: {node.name}")
    elif isinstance(node, BinaryOpNode):
        left_val = eval_node(node.left, env)
        right_val = eval_node(node.right, env)
        if node.op == '+':
            return left_val + right_val
        elif node.op == '-':
            return left_val - right_val
        elif node.op == '*':
            return left_val * right_val
        elif node.op == '/':
            if right_val == 0:
                raise ValueError("Division by zero")
            return left_val / right_val
        elif node.op == '^':
            return left_val ** right_val
    elif isinstance(node, UnaryOpNode):
        operand_val = eval_node(node.operand, env)
        if node.op == '+':
            return operand_val
        elif node.op == '-':
            return -operand_val
    elif isinstance(node, FunctionCallNode):
        func_name = node.name
        if func_name not in FUNCTIONS:
            raise ValueError(f"Undefined function: {func_name}")
        func = FUNCTIONS[func_name]
        arg_vals = [eval_node(arg, env) for arg in node.args]
        return func(*arg_vals)
    else:
        raise SyntaxError("Invalid AST node")  
    
    

if __name__ == "__main__":
    print(evaluate("2 + 3 * 4"))  # 14.0
    print(evaluate("(2 + 3) * 4"))  # 20.0
    print(evaluate("x + y", {"x": 1, "y": 2}))  # 3.0
