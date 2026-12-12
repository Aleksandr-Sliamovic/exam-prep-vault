---
name: exam-setup
description: First-time setup of the exam prep vault, or adding another exam. Use when Exams.md has no exams yet, or when the student says which exams they have and when ("I have a stats exam on 12 June", "set up", "add an exam").
---
# Exam setup

Goal: `Exams.md` filled in, one folder per course, and a first schedule, after as few questions as
possible.

## 1. Ask what is missing
Take everything you can from what the student already said. Ask for the rest in **one** message:

- **Needed:** each course and its exam date.
- **Helpful:** exam length and format (open questions, multiple choice, essay, calculator or formula
  sheet allowed) · what is in scope · hours per day they can study · days they can't · what they find hard.

Don't block on the helpful ones. Record unknowns as "unknown" and as open questions in the exam plan.
If a date has no year, use the next time it occurs. State the weekday so the student can catch a mistake.

## 2. Fill in `Exams.md`
- Give each course a short, unique code of 2–6 capital letters (`MA`, `MICRO`, `HIST`). No code may be
  the start of another one.
- Sort the table by exam date. Write dates as `YYYY-MM-DD (Mon)`.
- `Skills`: one or more of proofs, calculations, graphs, explanations, memorisation, programming.
  Make a first guess from the course, and correct it once you have seen the past exams.

## 3. Create the course folders
For each course create `Courses/<CODE>/` with `Sources/Slides`, `Sources/Textbook`,
`Sources/Past Exams`, `Sources/Other`, `Topics/img` and `Practice`, plus these files from
`.claude/templates/`:

| Template | File |
|---|---|
| `Exam Plan.md` | `<CODE> Exam Plan.md` |
| `Cheat Sheet.md` | `<CODE> Cheat Sheet.md` |
| `Topic Index.md` | `Topics/<CODE> Index.md` |
| `Practice Index.md` | `Practice/<CODE> Practice Index.md` |

Never overwrite a course folder or file that already exists.

## 4. Create or update `Study Schedule.md`
Use the template and the schedule rules in `CLAUDE.md`. Without sources you don't know the topics yet,
so only plan which course gets which days, the mocks and the review days. Say that the topics come
once the sources are in.

## 5. Tell the student what to do next
Keep it short: the exams with days left, and the exact folders to put files in. Ask for **past exams
with solutions first**, because they shape the plan most, then slides, then the textbook. They say "I added
the files" when ready. If a `Sources/` folder already has files, go straight to `process-sources`.
