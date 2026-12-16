class Solution:
    def characterReplacement(self, s: str, k: int) -> int:


        left = 0
        right = 0

        counts = [0] * 26
        max_freq = 0
        best = 0

        while right < len(s):
            # 1. add s[right] to the window
            idx = ord(s[right]) - ord('A')
            counts[idx] += 1

            # 2. update the most frequent count
            max_freq = max(max_freq, counts[idx])

            # 3. if the window needs more than k replacements, shrink it
            if (right - left + 1) - max_freq > k:
                counts[ord(s[left]) - ord('A')] -= 1
                left += 1

            # 4. record the best window size
            best = max(best, right - left + 1)

            # 5. move right forward
            right += 1

        return best
                


        