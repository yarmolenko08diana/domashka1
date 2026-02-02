def valid (self, s: str) -> bool:
        stack = []
        parenth = {
            "(": ")",
            "{": "}",
            "[": "]"
        }
        for ch in s:
            if ch in parenth:
                stack.append(ch)
            else:
                if stack and parenth[stack.pop()] == ch:
                    continue
                else:
                    return False
        return not stack