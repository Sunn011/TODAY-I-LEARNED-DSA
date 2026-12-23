class Solution:
    def frequencySort(self, s: str) -> str:
        d = {}
        for i in s:
            d[i] = d.get(i,0) + 1
        ans = sorted(d.items(), key=lambda x: x[1],reverse = True)

        an = ''
        for i in ans :
            an += i[0] *i[1]
        return an
