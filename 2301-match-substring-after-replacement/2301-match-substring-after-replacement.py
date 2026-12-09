class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        replace = {}

        for old, new in mappings:
            if old not in replace:
                replace[old] = set()
            replace[old].add(new)

        for i in range(len(s) - len(sub) + 1):
            match = True

            for j in range(len(sub)):
                if s[i + j] == sub[j]:
                    continue

                if sub[j] not in replace or s[i + j] not in replace[sub[j]]:
                    match = False
                    break

            if match:
                return True

        return False
       
