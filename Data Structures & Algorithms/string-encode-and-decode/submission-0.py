class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_parts = []
        for word in strs:
            count = len(word)
            encoded_parts.append(str(count)+"#"+ word)
        return "".join(encoded_parts)

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i : j])
            word_chars = []
            pos = j + 1
            count = 0
            while count < length:
                word_chars.append(s[pos])
                pos += 1
                count += 1
            result.append("".join(word_chars))
            i = pos
        return result

