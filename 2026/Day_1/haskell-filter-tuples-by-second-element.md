# Haskell: Filtering a List of Tuples by the Second Element

> **Source:** Saved conversation with Claude (Anthropic's AI assistant, model Claude Opus 5.5) in Claude Code, on 2026-12-05.
> The question was asked by the user; the answer below was written by Claude.

## Question (user)

> How can I filter a list of tuples in Haskell based on a list of integers. I want to compare the list of integers with the second item in the tuple.

## Answer (Claude)

Use `filter` and check whether the tuple's second element is in your list with `elem`:

```haskell
filterBySnd :: [Int] -> [(a, Int)] -> [(a, Int)]
filterBySnd keys = filter (\(_, y) -> y `elem` keys)
```

Example:

```haskell
ghci> filterBySnd [2, 4] [("a", 1), ("b", 2), ("c", 3), ("d", 4)]
[("b",2),("d",4)]
```

### Other ways to write it

- List comprehension:
  ```haskell
  [t | t@(_, y) <- tuples, y `elem` keys]
  ```
- Point-free:
  ```haskell
  filter ((`elem` keys) . snd) tuples
  ```
- To keep the tuples whose second element is **not** in the list, use `notElem` instead of `elem`.

### For large lists

`elem` checks the list one item at a time, so the whole filter takes O(n·m) time. With large Advent of Code inputs, put the integers in a `Set` first:

```haskell
import qualified Data.Set as Set

filterBySnd :: [Int] -> [(a, Int)] -> [(a, Int)]
filterBySnd keys = filter ((`Set.member` keySet) . snd)
  where keySet = Set.fromList keys
```

This brings it down to O(n log m). `Data.Set` comes from the `containers` package, which is installed with GHC.
