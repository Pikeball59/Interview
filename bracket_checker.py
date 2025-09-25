from stack import Stack

def check_skobki_balance(skobki_string):
    stack = Stack()
    skobki_pairs = {')': '(', ']': '[', '}': '{'}

    for char in skobki_string:
        if char in '([{':
            stack.push(char)
        elif char in ')]}':
            if stack.is_empty():
                return "Несбалансированно"
            last_open = stack.pop()
            if last_open != skobki_pairs[char]:
                return "Несбалансированно"

    return "Сбалансированно" if stack.is_empty() else "Несбалансированно"