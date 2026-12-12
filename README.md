# Exam Prep Vault

An [Obsidian](https://obsidian.md) vault with instructions for an AI agent that helps you study.
Tell it which exams you have and when, drop in your slides, textbook and past exams, and it builds:

- **an exam plan per course**: scope, topics, what past exams ask and where the points are
- **one study schedule for all your exams**, down to which past-exam questions to do on which day
- **topic notes** that follow your professor's notation and cite the page they came from
- **cheat sheets and practice sets** with hidden hints and solutions

It also quizzes you, checks your solutions, marks your mock exams and rebuilds the plan when you fall behind.

No course material is included. You add your own.

## What you need

- [Obsidian](https://obsidian.md) (free, no plugins needed)
- [Claude Code](https://claude.com/claude-code), which this was made for. Other agents that read
  `AGENTS.md` and can edit files should work too, but haven't been tested.
- Optional: Python with `pip install pymupdf matplotlib`, for reading scanned or handwritten PDFs,
  checking calculations and drawing graphs

## Getting started

**1. Get the vault.** Click **Use this template** on GitHub, download the ZIP, or run:

```
git clone https://github.com/Aleksandr-Sliamovic/exam-prep-vault.git
```

In Obsidian, choose **Open folder as vault** and pick the folder. Already have a vault? Put the whole
folder inside it as a subfolder.

**2. Start the agent in this folder** (the one with `CLAUDE.md` in it) and tell it about your exams:

> I have Linear Algebra on 17 June (3 hours, lots of proofs) and Microeconomics on 14 June. I can study
> about 7 hours a day, but not on the 10th. I find proofs hard.

It creates a folder for each course and a first schedule.

**3. Add your material** to `Courses/<CODE>/Sources/`:

| Folder | What goes in |
|---|---|
| `Past Exams/` | old exams **and solutions**. These shape the plan most |
| `Slides/` | lecture slides |
| `Textbook/` | the book, or just the chapters you need |
| `Other/` | syllabus, exercise sheets, anything the professor said about the exam |

**4. Say "I added the files".** It works out the topics, analyses the past exams, fills in the schedule
and starts writing notes. With a lot of material this takes a while and uses a lot of tokens; you can
stop after any note and continue later.

## Things to ask

| You say | You get |
|---|---|
| "Make the note for determinants" | a topic note from your sources |
| "Practice set for oligopoly" | exam-style problems with hidden solutions |
| "Quiz me" | one question at a time, with feedback |
| "Check my solution" | the first wrong step and why, not the whole answer |
| "Mark my mock" | points per question and your weakest topics |
| "I was sick for two days, update the plan" | a rebuilt schedule from today |

## What's inside

```
Exams.md              your exams, dates, study time and preferences
Study Schedule.md     the day-by-day plan for all exams (created during setup)
Courses/<CODE>/       Sources, Topics, Practice, exam plan and cheat sheet per course
CLAUDE.md             the agent's instructions
.claude/skills/       the setup and source-processing procedures
.claude/templates/    templates for notes, plans and practice sets
tools/pdf_pages.py    reads PDFs as text or page images
```

To change how notes look or how the agent works, edit the templates and `CLAUDE.md`. Folders that start
with a dot are hidden in Obsidian, so open them in a file manager or text editor.

## Good to know

- **Your sources stay out of git.** `.gitignore` skips every `Sources/` folder, because slides, books
  and exams are usually copyrighted. The notes are *not* skipped, so keep your copy private if you push it.
- The agent sends the files it reads to its AI provider. Check that you're allowed to use your course
  material that way.
- **AI makes mistakes.** Notes cite their sources so you can check them. When something looks off,
  trust your professor.

## License

[MIT](LICENSE)
