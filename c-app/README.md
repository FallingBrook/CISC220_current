# C Sprint: a day-by-day C course for the CISC220 final

A study app built from the course's C notebooks in `c/`, Assignment 4, and the past finals in
`bash/Bash-Past-Tests/`. It starts from no C knowledge on November 1, gets you through Assignment 4 (due
November 6), and prepares you for the closed-book, handwritten **C final on Thursday, December 10**.

## Open the app

Open `c-app/index.html` in a browser, or use the published web page (Claude marks your practice answers there).
Progress is saved in that browser; move it with *Progress & backup*.

## The plan

Re-planned on Sunday, November 22. The lesson files keep their course-order numbers (`content/dayN.json` is
Lesson N, and its lab is `./cdrill.sh start N`); `content/plan.json` says which lessons each calendar day covers,
so a day can mix lessons. Progress is stored by lesson and item, so it carries over from the old plan.

| Day | Date | What (lessons) |
|---|---|---|
| 1–5 | Nov 1–5 | First program, types and control flow, strings and argv (concat2.c), functions and math (sin.c), binary (sumones.c) |
| 6 | Nov 6 | Assignment 4 due |
| 7 | Sun Nov 22 | **A5 part 1**: header files and include guards (8), pointers (11), pointer arithmetic (12), walking strings (16); write a5.h, strind, strmaxfreq |
| 8 | Mon Nov 23 | **A5 part 2**: memcpy and memmove (17), the heap (18), `char **` and realloc (19); write strrepeat, strselfcat, strinsert; **submit by midnight** |
| 9 | Nov 24 | The rest of pointers and strings (12, 16, 17) |
| 10–14 | Nov 25–29 | Scope and lifetime (7), structs (13, 19), arrays in depth (14), integers and bitwise operations (8–10), floating point (10) |
| 15 | Nov 30 | Review day |
| 16–21 | Dec 1–6 | The qstr string type (20–21), linked stack (23–24), generic stack (25), file I/O (26–27) |
| 22–23 | Dec 7–8 | Past-exam practice |
| 24–25 | Dec 9–10 | Summary sheet and early night, then the exam |

Most days are 3–4 short lessons, about 1.5 hours. Each lesson day has check questions and hands-on steps,
flashcards on a spaced schedule, a quick quiz, handwriting exercises (worked, fill in the blanks, blank page), and
an optional lab.

## Labs and the Assignment 4 checker

```bash
cd ~/CISC220_current/c-app/drills
./cdrill.sh start 3          # shows Lesson 3's lab tasks and makes ~/cisc220_c/day3/
./cdrill.sh check 3          # compiles your programs and tests them against reference programs
./cdrill.sh a4               # tests ~/CISC220_A4/concat2.c, sin.c and sumones.c against the assignment's examples
```

The A4 checker contains only expected outputs from the assignment, never solution code. Don't open
`drills/days/` or `drills/solutions/` before trying the labs: they contain the answers.

Compile `sin.c` and `sumones.c` with `-lm` **after** the source file (`gcc -o sin sin.c -lm`); the assignment's
`gcc -o sin -lm sin.c` fails to link on Ubuntu.

## Past-exam practice

`content/practice/` holds the C questions Prof. Ma lists as relevant from the papers available here (2014F Q3, Q4,
Q6, Q7; 2015F Q4, Q6; 2016F Q3, Q4, Q5; April 2022 Q2–Q6), each followed by a close variant: 50 questions. Papers
on his list that aren't in the repo yet: 2016F2, 2017F, 2018F, 2019F, April 2023.

## For maintainers

- Plan: `content/plan.json`. Lessons: `content/dayN.json` (format in `content/SPEC.md`). Summary sheet:
  `content/cheatsheet.json`.
- App source: `src/`. Run `python3 build.py` to rebuild `index.html` and `dist/artifact.html`.
- Check a lab day's references: `./cdrill.sh selftest N`.
