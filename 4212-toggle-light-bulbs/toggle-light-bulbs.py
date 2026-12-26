class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d = {}
        for b in bulbs:
            d[b] = d.get(b,0)+1

        ans = [k for k,v in d.items() if v % 2 != 0]

        return sorted(ans)