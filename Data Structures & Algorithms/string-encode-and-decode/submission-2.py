class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            encoded += str(len(s)) + "|" + s
        return encoded

        
    def decode(self, s: str) -> List[str]:
        decoded = []
        start = 0
        delimiter_idx = 0
        while start < len(s):
            delimiter_idx = start
            while s[delimiter_idx] != "|":
                delimiter_idx += 1
            length = int(s[start:delimiter_idx])
            decoded.append(s[delimiter_idx + 1:delimiter_idx + 1 + length])
            start = delimiter_idx + 1 + length
        return decoded
