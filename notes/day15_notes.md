# Day 15 Notes - Sunday 13 Dec 2026

Week 3, day 1. I was away from home on my other laptop. I did three cold redos (#347, #219, #205), three new problems (#278, #69, #27), and made the `python-week3` repo. The React frontend for the expense API (list, add, delete) was finished late on Saturday night, so it is noted here too.

## What I did

| Block | Done |
|---|---|
| LeetCode redos (cold) | #347, #219, #205 |
| LeetCode new | #278, #69 (binary search), #27 (finished Monday afternoon) |
| Repo | Created `python-week3` and cloned it on the other laptop |
| Frontend (Sat night) | React app with Vite: list expenses, add with error message, delete. Repo `expense-tracker-frontend` |
| Tracker | Updated after each problem |

## New things I learned

- **Binary search on a range, not an array (#278).** `n` is a number, so the search runs over `1..n`. When `mid` is bad, the answer is `mid` or earlier, so `right = mid`. When `mid` is good, `left = mid + 1`. Loop with `while left < right`.
- **First true vs last true.** #278 looks for the first version that is bad. #69 looks for the last number whose square is `<= x`: save `ans = mid` and move `left = mid + 1`. Same loop, different bookkeeping.
- **Bucket sort for top K (#347, read only).** Counts are at most `len(nums)`, so use the count as an index into a list of buckets, then walk from the highest count down. O(n) instead of O(n log n).
- **`sorted(counts, key=counts.get, reverse=True)`** sorts a dict's keys by their values.
- **Swap-with-last removal (#27).** When `nums[i] == val`, overwrite it with the last element and shrink the end. Don't move `i`, because the new value still needs checking.
- **React `useEffect`.** The empty array `[]` means "run once". Putting `expenses` in the array made an endless loop, because every fetch stores a new array.
- **`fetch` does not fail on 400 or 422.** Check `res.ok` yourself.
- **POST with `fetch`:** `method`, a `Content-Type` header, and `JSON.stringify(...)` for the body. Convert the amount with `Number(...)`.
- **DELETE:** the id goes in the URL (`${API}/expenses/${id}`), with no body.
- **CORS:** the API must list the page's origin in `allow_origins`, or the browser blocks the call.
- **Controlled inputs** need both `value` and `onChange`, or clearing the state doesn't clear the box.

## LeetCode today

| # | Problem | Idea |
|---|---|---|
| 347 (redo) | Top K Frequent Elements | Count in a dict, sort the keys by count |
| 219 (redo) | Contains Duplicate II | Dict of the last index of each value |
| 205 (redo) | Isomorphic Strings | One dict `s -> t`, plus a check that `t[i]` isn't already used |
| 278 | First Bad Version | Binary search on `1..n`, `right = mid` when bad |
| 69 | Sqrt(x) | Binary search on the answer, keep the last `mid` that works |
| 27 | Remove Element | Two pointers, overwrite with the last element |

## Mistakes today

| Mistake | Fix |
|---|---|
| #278: used `n[mid]` as if `n` were an array | `n` is a number. Pass `mid` straight to `isBadVersion` |
| React: `[expenses]` in the `useEffect` array | Use `[]`. Refresh with a `loadExpenses()` function after add or delete |
| React delete: `{API}` without `$`, id sent in a body | `${API}/expenses/${id}`, no body |
| React: `useState([])` for text inputs, and inputs without `value` | `useState("")` and `value={...}` on the input |
| #27: `count` cap in the loop | It works, but `while i <= k` says what it means |

## Remarks

- The streak held while I was away from home: three redos and three new problems on a travel day.
- Explaining #278 with a table of `left`, `right` and `mid` made it clear. Tracing by hand beats guessing.
- I decided linked lists are better done at home, so they moved to Tuesday or later.

## Still confusing / to revisit

- Why `right = mid` and not `mid - 1` for the first-true search, until I can say it without a trace.
- Linked lists, not started.
- Transactions in SQLite (`commit`, `rollback`).

## Open items

- Regex lecture, still pending.
- PATCH in the React frontend (optional).
- Week 1 README: swap #217 for #26, unless #217 was really done.

## Tomorrow (Monday 14 Dec)

- Redo #560, cold.
- Commit and push.
