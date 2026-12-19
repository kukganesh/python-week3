# Python Week 3: Authentication, Testing and the Frontend

Seven days (Sun 13 Dec to Sat 19 Dec 2026). The goal of the week was to finish the first project properly: user accounts with JWT login, error handling, tests, a deployed frontend, and READMEs with live links. Docker was the one item that moved to the next week.

## Project of the week

**Expense Tracker**, now with accounts. Each user registers, logs in, and sees only their own expenses.

- API: https://github.com/kukganesh/expense-tracker-api (FastAPI, Pydantic, SQLite, bcrypt, PyJWT)
- Live API: https://expense-tracker-api-c9bu.onrender.com (docs at `/docs`)
- Frontend: https://github.com/kukganesh/expense-tracker-frontend (React with Vite)
- Live site: https://expense-tracker-frontend-lime-chi.vercel.app/

The free host sleeps after about 15 minutes idle, so the first request can take around 50 seconds. Demo data can reset when it restarts, so you may need to register again.

## What I covered

- Password hashing with bcrypt, and why a hash is not encryption
- JWT: signing, expiry, the `sub` field, and why a token is signed but not hidden
- `Depends`, `HTTPBearer` and a `get_current_user` check on every protected endpoint
- Per-user data: a `user_id` column, the owner taken from the token, and 401, 403, 404 and 409 used for the right reasons
- `SECRET_KEY` as an environment variable on Render, never in the code
- React: PATCH (edit), register, login, sending the token, `localStorage`, and automatic logout on an expired token
- Deployment: the frontend on Vercel, CORS between the two sites
- Git: working on a branch until a change was safe to deploy, then merging
- pytest: `TestClient`, a throwaway database, and six tests

## Days

| Day | Date | Focus |
|---|---|---|
| 15 | Sun 13 Dec | Three cold redos, binary search (#278, #69) and #27, the `python-week3` repo. The React frontend (list, add, delete) was finished the night before |
| 16 | Mon 14 Dec | A light day away from home: #27 and a redo of #560 |
| 17 | Tue 15 Dec | Linked lists (six new problems), PATCH in React, frontend on Vercel, CORS fixed, page styled |
| 18 | Wed 16 Dec | Redos #3 and #567, four new problems, JWT: register, login and the token |
| 19 | Thu 17 Dec | JWT finished: per-user expenses, login and register in React, merged and live, READMEs |
| 20 | Fri 18 Dec | Redos #560 and #739, the monotonic stack idea, #496 |
| 21 | Sat 19 Dec | Redo #206, #496 stack version, #852, #83, pytest with six tests, Docker install |

## LeetCode this week

33 solves: 19 new problems and 14 redos. Patterns: binary search (on a range, first-true, and a mountain array), linked lists (reverse, middle, cycle, merge, remove the nth node, palindrome, remove values, remove duplicates), stacks (simulation and the monotonic stack), and redos of prefix sums, sliding windows and hashmaps.

The tracker lists every problem with its pattern, the date and the next redo. Redos are for patterns worth memorizing, not for every problem.

## What I learned

- _Write 3 or 4 points in your own words. Some ideas from this week: the owner of a row comes from the token and never from the request; a JWT is signed but anyone can read it; why `useEffect(..., [token])` is needed instead of calling `loadExpenses()` right after `setToken(...)`; what a monotonic stack is._

## What went wrong

- _Pick one or two real mistakes. Ideas: `HTTPException(...)` without `raise`, so a bad token crashed with a 500; checking the owner before checking that the row exists; the `.map is not a function` crash when the API got locked; the Logout button with `() => {logout}`, which never called the function._

## Next week

- AI project: a RAG app with the an API, built on the same pieces (FastAPI, login, a database, deployment)
- Docker basics (moved from this week)
- Resume and GitHub cleanup, then start applying
- DSA: recursion and trees, plus the scheduled redos

## Folders

```
python-week3/
    day15 ... day21/   # LeetCode lists per day
    notes/             # daily notes
    README.md
```