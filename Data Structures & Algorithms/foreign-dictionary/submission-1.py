class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        graph = defaultdict(list)
        for word1, word2 in zip(words, words[1:]):
            for i in range(min(len(word1), len(word2))):
                if word1[i] != word2[i]:
                    graph[word1[i]].append(word2[i])
                    break
            else:
                if len(word1) > len(word2): return ""
        letters = set("".join(words))
        indegree = defaultdict(int)
        for l in letters:
            for v in graph[l]:
                indegree[v] += 1
        res = ""
        q = deque(c for c in graph if indegree[c] == 0)
        while q:
            node = q.popleft()
            res += node
            for nei in graph[node]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    q.append(nei)
        if len(res) != len(letters): return ""
        return res