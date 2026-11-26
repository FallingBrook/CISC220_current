# C Sprint: a day-by-day C course for the CISC220 final

A study app built from the course's C notebooks in `c/`, Assignment 4, and the past finals in
`bash/Bash-Past-Tests/`. It starts from no C knowledge on November 1, gets you through Assignment 4 (due
November 6), and prepares you for the closed-book, handwritten **C final on Thursday, December 10**.

## Open the app

Open `c-app/index.html` in a browser, or use the published web page (Claude marks your practice answers there).
Progress is saved in that browser; move it with *Progress & backup*.

## The plan

Re-planned on Thursday, November 26, around Assignment 6 (due Sunday, December 6). The lesson files keep their
course-order numbers (`content/dayN.json` is Lesson N, and its lab is `./cdrill.sh start N`); `content/plan.json`
says which lessons each calendar day covers, so a day can mix lessons. Progress is stored by lesson and item, so it
carries over from the old plan.

| Day | Date | What (lessons) |
|---|---|---|
| 1–6 | Nov 1–6 | First program to binary (1–5); Assignment 4 due |
| 7–8 | Nov 22–23 | Assignment 5: header files, pointers, walking strings, memcpy/memmove, the heap, realloc |
| 9 | Thu Nov 26 | Structs and typedef (13, 19) |
| 10 | Fri Nov 27 | Linked nodes, the stack, push and pop (23, 24); **A6: set up, init2, init3, length** |
| 11 | Sat Nov 28 | Walking and freeing a list, `void *` elements, pointers to functions (24, 25); **A6: print, print_int, print_str** |
| 12 | Sun Nov 29 | Removing a node, file I/O with fgets (25, 26); **A6: deepcopy, copy_int, readfile** |
| 13 | Mon Nov 30 | Scope and lifetime, memory as bytes (7, 12); **A6: full check with `./cdrill.sh a6`** |
| 14–19 | Dec 1–6 | Pointers and strings (12, 16, 17), arrays (14), integers and bitwise operations (8–10), floats (10), file positions (27), the qstr string type (20–21); **A6 due Dec 6** |
| 20–21 | Dec 7–8 | Past-exam practice |
| 22–23 | Dec 9–10 | Summary sheet and early night, then the exam |

Most days are 4 short lessons, about 1.5 hours, plus assignment time on A6 days. Each lesson day has check questions and hands-on steps,
flashcards on a spaced schedule, a quick quiz, handwriting exercises (worked, fill in the blanks, blank page), and
an optional lab.

## Labs and the Assignment 4 checker

```bash
cd ~/CISC220_current/c-app/drills
./cdrill.sh start 3          # shows Lesson 3's lab tasks and makes ~/cisc220_c/day3/
./cdrill.sh check 3          # compiles your programs and tests them against reference programs
./cdrill.sh a4               # tests ~/CISC220_A4/concat2.c, sin.c and sumones.c against the assignment's examples
./cdrill.sh a6               # tests ~/A6_files/node.c and demo.c: the demo output, each function, and valgrind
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
