class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            encoded += str(len(s)) + "|" + s
        return encoded

        
    def decode(self, s: str) -> List[str]:
        decoded = []
        start = 0
        end = len(s)
        delimiter_idx = 0
        while True:
            if start == end:
                break
            for i in range(start, len(s)):
                if s[i] == "|":
                    delimiter_idx = i
                    break
            text_len = s[start:delimiter_idx]
            prefix_len = start + len(text_len) + 1
            decoded.append(s[prefix_len:prefix_len + int(text_len)])
            start = prefix_len + int(text_len)
        return decoded
