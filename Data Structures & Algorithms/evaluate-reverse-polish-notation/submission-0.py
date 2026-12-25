class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        if not tokens:
            return 0
        stack = []
        for token in tokens:
            if token not in {"+", "-", "*", "/"}:
                stack.append(int(token))
            else:
                match token:
                    case "+":
                        op1 = stack.pop()
                        op2 = stack.pop()
                        stack.append(op2 + op1)
                    case "-":
                        op1 = stack.pop()
                        op2 = stack.pop()
                        stack.append(op2 - op1)
                    case "*":
                        op1 = stack.pop()
                        op2 = stack.pop()
                        stack.append(op2 * op1)
                    case "/":
                        op1 = stack.pop()
                        op2 = stack.pop()
                        stack.append(int(op2 / op1))
        return stack.pop()
        