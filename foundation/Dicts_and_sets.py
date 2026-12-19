# Dicts and sets
# Both are hash tables, so lookup, insert and delete average O(1).

'''
Idioms you'll use all the time

    - Two Sum: idx = {}, then for each number check whether target - x is in idx before storing x.
    - Prefix sums: count = {0: 1}, then look up prefix - k.
    - Dicts keep insertion order (guaranteed since 3.7).

Gotchas

    - Keys have to be hashable. Lists and sets can't be keys, but tuples and frozensets can, so write seen.add((r, c)) and groups[tuple(sorted(word))].
    - If you add or delete keys while looping over a dict, you get a RuntimeError. Loop over list(d) instead.
    - {} is an empty dict. An empty set is set().
'''
# d = {}
# k,v = 1,'shashwat'
# d[k] = v
# d.get(k, 0)             # default instead of a KeyError
# d[k] = d.get(k, 0) + 1  # manual counting
# for k, v in d.items(): ...
# k in d                  # O(1)
# del d[k]; d.pop(k, None)

dd = {
    'a': 1,
    'b': 2,
    'c': 3,
}

print(dd)
print(dd['a'])
print(dd['a'])
print(dd.get('a'))
print(dd.get('d'))
print(dd.get('c', 0) + 1)
print(dd.get('f', 0) + 1)
print(dd)

# s = set(); s.add(x); s.discard(x)   # discard won't raise
# a | b, a & b, a - b                 # union, intersection, difference
# seen = set()                        # the classic "visited" set