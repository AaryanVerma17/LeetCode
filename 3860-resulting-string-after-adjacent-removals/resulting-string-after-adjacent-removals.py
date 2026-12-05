class Solution:
    def resultingString(self, s: str) -> str:
        kept_letters = []
        for letter in s:
            if len(kept_letters) > 0:
                last_letter = kept_letters[-1]
                difference = abs(ord(last_letter) - ord(letter))
                if difference == 1 or difference == 25:
                    kept_letters.pop()
                    continue
            kept_letters.append(letter)
        return "".join(kept_letters)