a = [3, 1, 4, 1, 5]
a.append(9)        # O(1)
# a.pop()            # O(1), removes from the end
# a.pop(0)           # O(n), shifts everything left (use a deque instead)
# a.insert(0, x)     # O(n)
# x in a             # O(n), so use a set for lookups
# a[::-1]            # reversed copy
# a[i:j]             # copy of i..j-1, costs O(j-i)
m,n=2,2
grid = [[0]*m for _ in range(n)]   # 2D grid, the right way
print(grid)
print(a[::-1])
a = [0, 1, 2, 3, 4, 5]
print(a[1:5:2]) #[1, 3]
print(a[-3:]) # [3, 4, 5]
print(a[::-2]) # [5, 3, 1]
g = [[0]*2]*2
g[0][0] = 7
print(g)

print([[0]*2]*2)
'''
Gotchas

    - [[0]*m]*n puts the same row object in the list n times, so editing one row edits all of them.
    - Every slice makes a copy. Slicing inside recursion (for example helper(arr[1:])) quietly turns O(n) into O(n²). Pass indices instead.
    - a.sort() returns None, while sorted(a) returns a new list.
    - Negative indices: a[-1] is the last element, a[-k:] is the last k.

'''

# split: string to list
"a,b,c".split(",")       # ['a', 'b', 'c']
"  hi   there ".split()  # ['hi', 'there']  (no arg: any whitespace, trims ends, drops empties)
"a,,b".split(",")        # ['a', '', 'b']   (with an arg, empty pieces are kept)
"a b c".split(" ", 1)    # ['a', 'b c']     (maxsplit)
list("abc")              # ['a', 'b', 'c']  (to get single chars, use list(), not split)

# join: list to string
# The separator is the object you call it on, and the list is the argument:

",".join(['a', 'b', 'c'])   # 'a,b,c'
"".join(['a', 'e', 't'])    # 'aet'  (the anagram key from earlier)
" ".join(reversed(s.split()))  # reverse the words in a sentence
"".join(map(str, [1, 2, 3]))   # '123', since join only accepts strings