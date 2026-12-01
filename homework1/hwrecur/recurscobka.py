def check(s, i, stack):
    if i == len(s):
        return len(stack) == 0

    if s[i] == '(' or s[i] == '[' or s[i] == '{':
        stack.append(s[i])
    else:
        if len(stack) == 0:
            return False

        if s[i] == ')' and stack[-1] != '(':
            return False
        if s[i] == ']' and stack[-1] != '[':
            return False
        if s[i] == '}' and stack[-1] != '{':
            return False
