# C Sprint: a day-by-day C course for the CISC220 final

A study app built from the course's C notebooks in `c/`, Assignment 4, and the past finals in
`bash/Bash-Past-Tests/`. It starts from no C knowledge on November 1, gets you through Assignment 4 (due
November 6), and prepares you for the closed-book, handwritten **C final** (Sunday, December 20).

## Open the app

Open `c-app/index.html` in a browser, or use the published web page (Claude marks your practice answers there).
Progress is saved in that browser; move it with *Progress & backup*.

## The plan

Re-planned on Tuesday, December 1, after Day 10; the final-review days were added on December 15. The lesson files keep their course-order numbers
(`content/dayN.json` is Lesson N, and its lab is `./cdrill.sh start N`); `content/plan.json` says which lessons each
calendar day covers, so a day can mix lessons. Lessons listed under a day's `extra` are optional: they appear on the
day page but add no cards, quiz or writing. Progress is stored by lesson and item, so it carries over.

| Day | Date | What (lessons) |
|---|---|---|
| 1–6 | Nov 1–6 | First program to binary (1–5); Assignment 4 due |
| 7–8 | Nov 22–23 | Assignment 5: header files, pointers, walking strings, memcpy/memmove, the heap, realloc |
| 9–10 | Nov 26–27 | Structs; linked nodes, push and pop |
| 11 | Tue Dec 1 | Freeing lists, `void *` elements, pointers to functions, opening files (24–26); **A6: print, print_int, print_str, copy_int** |
| 12 | Wed Dec 2 | fgetc, fgets and fscanf, removing a node (25, 26); **A6: readfile, `./cdrill.sh a6`, submit early** |
| 13 | Thu Dec 3 | Scope and lifetime, returning pointers (7, 12) |
| 14 | Fri Dec 4 | strcat, strcmp, strchr, strstr; arrays and array algorithms (16, 17, 14) |
| 15 | Sat Dec 5 | Integer types, two's complement, bitwise operators, shifts and masks (8, 9) |
| 16 | Sun Dec 6 | Floats; the qstr string type (10, 20); **A6 due** |
| 17–18 | Dec 7–8 | Past-exam practice |
| 19 | Tue Dec 15 | **Final review 1:** pointers and the heap |
| 20 | Wed Dec 16 | **Final review 2:** strings by hand, argv, arrays of strings |
| 21 | Thu Dec 17 | **Final review 3:** files and complete programs |
| 22 | Fri Dec 18 | **Last days 1:** code templates (structs, malloc, realloc, strings; files and `main`), the exam's questions part 1 (count_char, struct with a pointer, reading a file); extra practice: sprint structs, heap, programs |
| 23 | Sat Dec 19 | **Last days 2:** the exam's questions part 2 (malloc with sizeof, the null terminator, realloc); redo Day 22 from a blank page; missed cards; one-page summary; extra practice: sprint strings |
| 24 | Sun Dec 20 | Final exam |

The last two days (Lesson 30, `content/day30.json`: templates and the exam's questions) and the exam sprint sets (Lesson 29, `content/day29.json`, now extra practice, listed under a day's `more`) are built from what a friend reported was on the exam (a struct and a
pointer to it, malloc with sizeof, the null terminator, realloc, `count_char`, no linked stack) and from the reference
sheet given in the exam (`bash/Bash-Past-Tests/exam_function_reference.pdf`): the flashcards drill what the sheet does
not give. The Friday and Saturday material of the earlier final review (structs and the stack; integers and traces)
is still there as optional extras.

The four final-review days (Lesson 28, five themes, `content/day28.json`) have, per theme, a condensed recap, 24 flashcards, a 10-question
quiz, five exam-style writing questions with rubrics (one with blanks, four from a blank page), and that theme's
past-paper questions.

Optional extras (less likely on the final): the opaque stack files (24), memory as bytes (12), sscanf (17), 2-D
arrays (14), shifts in depth and bit fields (10), buffering, fseek and update modes (27), and the second half of the
string type (21).

Most days are 3–5 short lessons, about 1.5 hours, plus assignment time on A6 days. Each lesson day has check questions and hands-on steps,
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

**Exam drill** (the practice page's first button, and the main step on Days 22–23): 94 questions, one at a time and
marked by Claude: your friend's exam questions (Lesson 30, every third question at first), the templates, the exam-sprint
sets (Lesson 29) and every likely past-exam original. A question you get wrong comes back four questions later and stays
until it is right; a missed past-exam question also brings its variant. The **extra round** holds the rest: variants,
the final-review sets (Lesson 28) and the unlikely topics (generic stack, bits, traces).


`content/practice/` holds every C question Prof. Ma lists as relevant this term, each followed by a variant:
122 questions (61 originals) from the 2014–2019 finals and the April 2022 and 2023 finals. The papers and his list
and clarifications are in `bash/Bash-Past-Tests/` (see `NOTES.md`). Bash questions on his list (2017 Q1 and Q2,
2018 Q1, 2019 Q2) are left out because this term's final is C only. The second 2016 paper (2016F2: 1B, 5B, 6B, 8B,
9B) is still to be added. Day 17 practises the April 2023 and 2022 papers; Day 18 the older ones.

## For maintainers

- Plan: `content/plan.json`. Lessons: `content/dayN.json` (format in `content/SPEC.md`). Summary sheet:
  `content/cheatsheet.json`.
- App source: `src/`. Run `python3 build.py` to rebuild `index.html` and `dist/artifact.html`.
- Check a lab day's references: `./cdrill.sh selftest N`.
