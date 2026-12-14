class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        text = ""
        count = 0

        for c in s:
            if c.isdigit():
                count = count * 10 + int(c)
            elif c == "[":
                stack.append((text,count));
                text = ""
                count = 0
            elif c == "]":
                mult, times = stack.pop()
                text = mult + text * times
            else:
                text += c
        
        return text