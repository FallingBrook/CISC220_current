# Past tests: what is relevant to this offering

Prof. Ma's list of past-final questions that are relevant this term (the final is **C only**, so the Bash
questions on these papers are skipped):

| Paper | File | Relevant questions |
|---|---|---|
| December 2014 | `final_2014F.pdf` | 1, 3, 4, 6, 7 |
| December 2015 | `final_2015F.pdf` | 1, 3, 4, 6 |
| December 2016 | `final_2016F.pdf` | 1, 3, 4, 5 |
| December 2016, second paper | (not uploaded yet) | 1B, 5B, 6B, 8B, 9B |
| December 2017 | `final_2017F.pdf` | 1, 2, 6 |
| December 2018 | `final_2018F.pdf` | 1, 3, 5, 6, 8 |
| December 2019 | `final_2019F.pdf` | 2, 3, 4, 5 |
| April 2022 | `final_2022W.pdf` | all except 1 |
| April 2023 | `final_2023W.pdf` | all |

## Prof. Ma's clarifications

- **December 2018, Q1** asks for a script that compiles a single-file C program, gives the user execute
  permission on the compiled program, and then updates the path. Ignore the part about updating the path:
  a Bash script can't do that. (It is a Bash question, so it is not in the C practice bank.)
- **December 2018, Q6** asks you to create a struct to hold information about cars (make, model and year),
  provide a function that prints the information in a struct where the function parameter is a pointer to a
  car struct, create and initialize two car structs with the information provided, and then print the two
  structs using your print function.
- **December 2019, Q3** refers to creating arrays on the heap: this simply means using `malloc` or `calloc` to
  allocate the array.

The C questions from these papers, each with a model answer and a variant, are in `c-app/content/practice/`
and in the C Sprint app's *Past-paper practice* page.

## Reference sheet given in the exam

`exam_function_reference.pdf` is the two-page summary (CISC220 Winter 2025 pages 15–16) handed out with the final:
bitwise operators, arrays and pointer syntax, malloc/free/realloc, sizeof, string literals, strlen, strcpy, sprintf,
strcat, strchr, memcpy, memmove, printf conversions, puts, scanf, fgets, fgetc, fscanf, rewind and feof. It does not
list struct syntax, `->`, fopen/fclose, calloc, strcmp, argc/argv or `size_t`, so those must be memorised.
