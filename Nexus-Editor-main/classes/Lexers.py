import re
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextCursor, QTextCharFormat, QColor

class Token:
    def __init__(self, type, value, length):
        self.type = type
        self.value = value
        self.length = length

    def __repr__(self):
        return f'Token({repr(self.type)}, {repr(self.value)}, {repr(self.length)})'

def tokenize(code):
    tokens = []
    code_length = len(code)

    # Define regular expressions for different token types
    regex_patterns = {
        'Comment': r'#.*?$|//.*?$|\'\'\'.*?\'\'\'',
        'Library_File': r'import\s+(\w+)\s+from\s+(\w+)',
        'Data_Type': r'\b(string|float|int|char|var)\b',
        'Initializers': r'\b(def|class|void|main|__init__|__main__)\b',
        'Keyword': r'\b(if|elif|else|while|for|return|endl|cout|cin|input|as|lambda)\b',
        'Keyword2': r'\b(randint|random|isempty|print|isfull|self|split|pop|push|append|find|and|or|not|import|from)\b',
        'Keyword3': r'\b(super|format|connect|clicked|triggered|SLOT|with|as|True|False|None)\b',
        'Escape_Sequence': r'\\[ntrvabfn\'"]',
        'Number': r'\b\d+(\.\d+)?\b',
        'String': r'\'(.*?)\'|\"(.*?)\"',
        'Identifier': r'\b\w+\b',
        'Unary_Operator': r'\*\*|//|\+\+|--|<<|<=|>=',
        'Operator': r'[+\-*/%><=]',
        'Punctuation': r'[()\[\]{},:;.\"\']'
    }
    
    # Combine all regex patterns into a single pattern
    combined_pattern = re.compile('|'.join(f'(?P<{type}>{pattern})' for type, pattern in regex_patterns.items()))

    # Tokenization using regular expressions
    for match in re.finditer(combined_pattern, code):
        for type, value in match.groupdict().items():
            if value is not None:
                if type != 'Library_File':
                    tokens.append(Token(type, value, len(value)))
    return tokens
