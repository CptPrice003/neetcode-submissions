class Solution:
    def minWindow(self, s: str, t: str) -> str:

        left = 0
        need = {}
        freq = {}
        count = len(set(t))
        min_left = 0
        min_right = 0
        min_len = float('inf')
        for char in t:

            need[char] = need.get(char, 0) + 1

        for right in range(len(s)):

            if s[right] in freq:

                freq[s[right]] += 1

            else:

                freq[s[right]] = 1

            if  s[right] in need and freq[s[right]] == need[s[right]]:

                count -= 1

            while count == 0:

                window = (right - left) + 1

                if window < min_len:

                    min_left = left
                    min_right = right
                    min_len = window

                freq[s[left]] -= 1

                if s[left] in need and freq[s[left]] < need[s[left]]:

                    count += 1
                

                left += 1

        return s[min_left : min_right + 1] if min_len != float('inf') else ""


        