"""
Project 1: Expression Evaluator - Tokenizer
Convert expression string to list of tokens.
"""
from enum import Enum, auto
from dataclasses import dataclass
from typing import List

class TokenType(Enum):
    NUMBER = auto()
    PLUS = auto()
    MINUS = auto()
    STAR = auto()
    SLASH = auto()
    CARET = auto()
    LPAREN = auto()
    RPAREN = auto()
    IDENTIFIER = auto()
    COMMA = auto()
    EOF = auto()

@dataclass
class Token:
    type: TokenType
    value: str
    position: int

def tokenize(expression: str) -> List[Token]:
    """
    Convert expression string to list of tokens.
    
    Args:
        expression: Mathematical expression string
    
    Returns:
        List of Token objects
    
    Raises:
        SyntaxError: For unexpected characters
    """
    # YOUR CODE HERE
    tokens = []
    i = 0
    length = len(expression)
    
    while i < length:
        char = expression[i]
        
        # Skip whitespace
        if char.isspace():
            i += 1
            continue
        
        # Handle numbers (including decimals)
        if char.isdigit() or (char == '.' and i + 1 < length and expression[i + 1].isdigit()):
            start = i
            has_decimal = False
            
            # Parse the number
            while i < length and (expression[i].isdigit() or expression[i] == '.'):
                if expression[i] == '.':
                    if has_decimal:
                        raise SyntaxError(f"Invalid number format at position {i}: multiple decimal points")
                    has_decimal = True
                i += 1
            
            # Extract the number
            num_str = expression[start:i]
            
            # Validate number format
            if num_str == '.':
                raise SyntaxError(f"Invalid number format at position {start}: standalone decimal point")
            
            tokens.append(Token(TokenType.NUMBER, num_str, start))
            continue
        
        # Handle identifiers (functions and variables)
        elif char.isalpha() or char == '_':
            start = i
            while i < length and (expression[i].isalnum() or expression[i] == '_'):
                i += 1
            identifier = expression[start:i]
            tokens.append(Token(TokenType.IDENTIFIER, identifier, start))
            continue
        
        # Handle single-character tokens
        elif char == '+':
            tokens.append(Token(TokenType.PLUS, '+', i))
            i += 1
        elif char == '-':
            tokens.append(Token(TokenType.MINUS, '-', i))
            i += 1
        elif char == '*':
            tokens.append(Token(TokenType.STAR, '*', i))
            i += 1
        elif char == '/':
            tokens.append(Token(TokenType.SLASH, '/', i))
            i += 1
        elif char == '^':
            tokens.append(Token(TokenType.CARET, '^', i))
            i += 1
        elif char == '(':
            tokens.append(Token(TokenType.LPAREN, '(', i))
            i += 1
        elif char == ')':
            tokens.append(Token(TokenType.RPAREN, ')', i))
            i += 1
        elif char == ',':
            tokens.append(Token(TokenType.COMMA, ',', i))
            i += 1
        else:
            raise SyntaxError(f"Unexpected character '{char}' at position {i}")
    
    # Add EOF token at the end
    tokens.append(Token(TokenType.EOF, '', length))
    
    return tokens

def tokenize_with_debug(expression: str) -> List[Token]:
    """Tokenize with debug output for testing."""
    try:
        tokens = tokenize(expression)
        print(f"Expression: '{expression}'")
        print(f"Tokens ({len(tokens)}):")
        for token in tokens:
            print(f"  {token.type.name:10} '{token.value}' at pos {token.position}")
        return tokens
    except SyntaxError as e:
        print(f"Error: {e}")
        return []

if __name__ == "__main__":
    # Test cases
    test_expressions = [
        "2 + 3 * (4 - 1)",
        "sin(x) + cos(y)",
        "3.14 * 2",
        "max(1, 2, 3)",
        "2.5.3",  # Invalid number - should raise error
        "x_1 + y_2",
        "1 + 2.5 - 3.75",
        "let x = 5",  # 'let' should be treated as identifier
    ]
    
    print("=" * 50)
    print("Expression Evaluator - Tokenizer Tests")
    print("=" * 50)
    
    for expr in test_expressions:
        print()
        tokenize_with_debug(expr)
pass

if __name__ == "__main__":
    tokens = tokenize("2 + 3 * (4 - 1)")
    for t in tokens:
        print(t)
