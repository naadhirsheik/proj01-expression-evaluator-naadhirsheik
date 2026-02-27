"""
Project 1: Expression Evaluator - Parser
Build an Abstract Syntax Tree from tokens.

Grammar:
  expr     -> term (('+' | '-') term)*
  term     -> factor (('*' | '/') factor)*
  factor   -> base ('^' factor)?          # Right associative
  base     -> NUMBER | IDENTIFIER | IDENTIFIER '(' args ')' | '(' expr ')' | '-' base
  args     -> expr (',' expr)*
"""
from dataclasses import dataclass
from typing import List, Union, Optional
from src.tokenizer import Token, TokenType, tokenize

# AST Node types
@dataclass
class NumberNode:
    value: float

@dataclass
class VariableNode:
    name: str

@dataclass
class BinaryOpNode:
    op: str
    left: 'ASTNode'
    right: 'ASTNode'

@dataclass
class UnaryOpNode:
    op: str
    operand: 'ASTNode'

@dataclass
class FunctionCallNode:
    name: str
    args: List['ASTNode']

ASTNode = Union[NumberNode, VariableNode, BinaryOpNode, UnaryOpNode, FunctionCallNode]

class Parser:
    """Recursive descent parser for expressions."""
    
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.pos = 0
    
    def parse(self) -> ASTNode:
        """Parse tokens and return AST root."""

        # YOUR CODE HERE
        node = self.expr()
        if self.current_token().type != TokenType.EOF:
            raise SyntaxError("Unexpected token after expression")     
        return node
    def current_token(self) -> Token:
        """Return the current token."""
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return Token(TokenType.EOF, '', self.pos)
    def eat(self, token_type: TokenType) -> Token:
        """Consume a token of the expected type."""
        token = self.current_token()
        if token.type == token_type:
            self.pos += 1
            return token
        raise SyntaxError(f"Expected token {token_type} but got {token.type}")
    def expr(self) -> ASTNode:
        """Parse an expression."""
        node = self.term()
        while self.current_token().type in (TokenType.PLUS, TokenType.MINUS):
            op_token = self.eat(self.current_token().type)
            right = self.term()
            node = BinaryOpNode(op_token.value, node, right)
        return node
    def term(self) -> ASTNode:
        """Parse a term."""
        node = self.factor()
        while self.current_token().type in (TokenType.STAR, TokenType.SLASH):
            op_token = self.eat(self.current_token().type)
            right = self.factor()
            node = BinaryOpNode(op_token.value, node, right)
        return node
    def factor(self) -> ASTNode:
        """Parse a factor."""
        node = self.base()
        if self.current_token().type == TokenType.CARET:
            op_token = self.eat(TokenType.CARET)
            right = self.factor()  # Right associative
            node = BinaryOpNode(op_token.value, node, right)
        return node
    def base(self) -> ASTNode:
        """Parse a base."""
        token = self.current_token()
        
        if token.type == TokenType.NUMBER:
            self.eat(TokenType.NUMBER)
            return NumberNode(float(token.value))
        
        elif token.type == TokenType.IDENTIFIER:
            self.eat(TokenType.IDENTIFIER)
            if self.current_token().type == TokenType.LPAREN:
                # Function call
                self.eat(TokenType.LPAREN)
                args = []
                if self.current_token().type != TokenType.RPAREN:
                    args.append(self.expr())
                    while self.current_token().type == TokenType.COMMA:
                        self.eat(TokenType.COMMA)
                        args.append(self.expr())
                self.eat(TokenType.RPAREN)
                return FunctionCallNode(token.value, args)
            else:
                # Variable
                return VariableNode(token.value)
        
        elif token.type == TokenType.LPAREN:
            self.eat(TokenType.LPAREN)
            node = self.expr()
            self.eat(TokenType.RPAREN)
            return node
        
        elif token.type == TokenType.MINUS:
            op_token = self.eat(TokenType.MINUS)
            operand = self.base()
            return UnaryOpNode(op_token.value, operand)
        
        raise SyntaxError(f"Unexpected token: {token.type} at position {token.position}")
    

def parse(expression: str) -> ASTNode:
    """Parse expression string to AST."""
    tokens = tokenize(expression)
    parser = Parser(tokens)
    return parser.parse()
