# Day 16 Notes - Monday 14 Dec 2026

Week 3, day 2. A light day: I was still away from home. I finished #27 from the day before and redid #560, which needed three hints. Committed and pushed.

## What I did

| Block | Done |
|---|---|
| LeetCode | #27 finished (submitted Monday afternoon), redo #560 with 3 hints |
| Git | Committed and pushed to `python-week3` |
| Tracker | #560 set to Redone 1, next cold redo on Fri 18 Dec |

## New things I learned

- **#560 Subarray Sum Equals K, the three things I forgot:**
  1. Start the dict as `{0: 1}`, for the empty prefix before the first number.
  2. Look up `total - k` **before** recording the current total.
  3. Add `d[total - k]` to the count, not 1, because the same total can appear more than once.
- **A subarray sum is the difference of two running totals.** At each number, count how many earlier totals equal `total - k`.
- **A redo that needs hints is still useful.** It shows which parts have not stuck yet. The next redo is Friday.

## LeetCode today

| # | Problem | Idea |
|---|---|---|
| 27 | Remove Element | Two pointers, overwrite with the last element |
| 560 (redo) | Subarray Sum Equals K | Prefix sums in a dict, start `{0: 1}`, look up before recording |

## Mistakes today

| Mistake | Fix |
|---|---|
| #560 redo: could not rebuild the idea cold, needed 3 hints | One more cold redo on Fri 18 Dec. Trace `[1,2,3]` with `k = 3` first |

## Remarks

- A weak day on the plan, but I kept the problem and the commit going while away from home.
- Build work (pytest, JWT auth) has not started yet. Linked lists too. Both start after I get home.

## Still confusing / to revisit

- #560: why the dict has to start as `{0: 1}`, until I can explain it without the trace.
- Linked lists, not started.

## Open items

- Regex lecture.
- PATCH in the React frontend (optional).
- Week 3 build track: pytest, then JWT auth, then Docker. These shift back by about two days.

## Redo schedule

- Tue 15 Dec: #238
- Wed 16 Dec: #3, #567
- Thu 17 Dec: #1456, #724, #303
- Fri 18 Dec: #560

## Tomorrow (Tuesday 15 Dec)

- Back home. Redo #238, then #206 Reverse Linked List.
- Regex lecture if there's time.
- Commit and push.
