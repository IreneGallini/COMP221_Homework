#!/usr/bin/env python3
"""
Find a path from a source word to a destination word, changing
one letter at a time, where every intermediate word is in the given word list.

Usage:
    python3 word_path.py <word_file> <source> <destination>

Example:
    python3 word_path.py threeletterwords.txt dog cat
"""

import sys
from collections import deque


def load_words(filename):
    with open(filename) as f:
        return {line.strip().lower() for line in f if line.strip()}


def differs_by_one(a, b):
    if len(a) != len(b):
        return False
    return sum(1 for x, y in zip(a, b) if x != y) == 1


def build_graph(words):
    """
    undirected graph as an adjacency list: each word maps to the set
    of words that differ from it by exactly one letter.
    """
    buckets = {}
    for word in words:
        for i in range(len(word)):
            pattern = word[:i] + "_" + word[i + 1:]
            buckets.setdefault(pattern, []).append(word)

    graph = {word: set() for word in words}
    for group in buckets.values():
        for w1 in group:
            for w2 in group:
                if w1 != w2:
                    graph[w1].add(w2)
    return graph


def bfs(graph, source, destination):
    """
    parent[v] is the vertex we came from when we first discovered v
    """
    parent = {source: None}
    queue = deque([source])

    while queue:
        u = queue.popleft()
        if u == destination:
            break
        for v in sorted(graph[u]):  # sorted so output is deterministic
            if v not in parent:     # "not in parent" means undiscovered
                parent[v] = u
                queue.append(v)
    return parent


def reconstruct_path(parent, source, destination):
    """
    backwards from destination to source then reverse
    """
    if destination not in parent:
        return []
    path = []
    current = destination
    while current is not None:
        path.append(current)
        current = parent[current]
    path.reverse()
    return path


def main():
    filename = sys.argv[1]
    source = sys.argv[2].lower()
    destination = sys.argv[3].lower()
    words = load_words(filename)
    graph = build_graph(words)
    parent = bfs(graph, source, destination)
    path = reconstruct_path(parent, source, destination)
    print(" -> ".join(w.upper() for w in path))
    print(f"({len(path) - 1} steps)")


if __name__ == "__main__":
    main()