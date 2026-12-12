---
name: process-sources
description: Turn newly added course material into a topic list, past-exam analysis, schedule and notes. Use when the student says they added slides, a textbook, past exams or other files, or when a Sources folder has files the exam plan doesn't list.
---
# Process sources

Work through one course at a time, nearest exam first.

## 1. Take stock
- List the files in `Courses/<CODE>/Sources/` and compare them with "About the sources" in the exam plan.
- If files are in the wrong folder, leave them there and work with them as they are.
- For each PDF, check whether the text is usable:
  `python tools/pdf_pages.py "<file>" --info`
  - Good text: `--text --pages 1-30`.
  - Scanned, handwritten, or garbled formulas: `--images --pages 1-16` and look at the images.
    Don't guess formulas from garbled text.
  - The tool needs PyMuPDF. If it is missing, ask before running `pip install pymupdf`, or use your
    own PDF reader.
- Read long books by table of contents first, then only the chapters in scope.
- Record what you learned in "About the sources": what each file is, which version to use, problems
  with the text, the offset between book pages and PDF pages, and the professor's notation.

## 2. Scope and topic list
- Find the scope in the syllabus, slides and anything the professor said about the exam. Note exclusions
  with their page ranges.
- Make one topic per concept that can be examined on its own (typically 8–15 per course), in course
  order or with the textbook's chapter numbers.
- Fill in the checklist in `<CODE> Exam Plan.md` and the table in `<CODE> Index.md`.

## 3. Past exams
- **First reserve mocks:** the 1–3 most recent full exams with solutions, as long as at least as many
  are left for practice. With only one or two exams, reserve one. List them under "Mock exams".
- You may read the mocks to analyse the pattern, but their questions must not appear anywhere else.
- Map every question to a topic: how often, how many points, what is asked again and again. If the
  course or professor changed, recent exams count more.
- Fill in "Past exam pattern" and the question bank. Correct `Skills` and the format in `Exams.md`.
- No past exams? Say so, and base priorities on the slides, the exercises and the syllabus.

## 4. Schedule
Rebuild `Study Schedule.md` with the rules in `CLAUDE.md`, now with topics and exact questions.

## 5. Report, then write the notes
Tell the student in a few lines: scope, where the points are, the open questions, and the plan for the
next days. Then write the topic notes in schedule order with the template. Finish and check each note
before starting the next one:
- every section filled in from the sources, with citations
- computations checked
- index, exam plan and cheat sheet updated, links working

If there is too much for one session, stop after a complete note and say which one is next.
