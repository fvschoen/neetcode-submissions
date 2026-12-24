import operator
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        ops = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            "/": operator.truediv}
        stack = []

        for c in tokens:
            if c in ops.keys():
                op1, op2 = stack.pop(), stack.pop()
                val = ops[c](op2, op1)
                stack.append(int(val))
            else: stack.append(int(c))

        return stack[-1]
