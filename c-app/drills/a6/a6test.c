/* Assignment 6 tests for node.c. Built by ./cdrill.sh a6 together with YOUR node.c and node.h.
 * It only calls your functions and checks the results against node.h's comments and the assignment;
 * it contains no solution code. */
#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include "node.h"

void *copystr(const void *str); /* provided in node.c */

static int pass = 0, total = 0;
static void result(int ok, const char *name, const char *detail) {
    total++;
    if (ok) { pass++; printf("PASS %s\n", name); }
    else printf("FAIL %s: %s\n", name, detail);
    fflush(stdout);
}

static void p_int(const void *v) { printf("%d", *(const int *) v); }
static void p_str(const void *v) { printf("%s", (const char *) v); }
static void *c_int(const void *v) { int *p = malloc(sizeof *p); *p = *(const int *) v; return p; }

/* Run print(s, f) and capture exactly what it writes to standard output. */
static char captured[4096];
static const char *capture_print(const node *s, ptr_to_print_f f) {
    fflush(stdout);
    FILE *tmp = tmpfile();
    int saved = dup(STDOUT_FILENO);
    dup2(fileno(tmp), STDOUT_FILENO);
    print(s, f);
    fflush(stdout);
    dup2(saved, STDOUT_FILENO);
    close(saved);
    rewind(tmp);
    size_t n = fread(captured, 1, sizeof captured - 1, tmp);
    captured[n] = '\0';
    fclose(tmp);
    return captured;
}
static void check_print(const char *name, const node *s, ptr_to_print_f f, const char *want) {
    const char *got = capture_print(s, f);
    char d[4300];
    snprintf(d, sizeof d, "expected \"%s\", got \"%s\"", want, got);
    result(strcmp(got, want) == 0, name, d);
}
static void check_len(const char *name, const node *s, size_t want) {
    size_t got = length(s);
    char d[100];
    snprintf(d, sizeof d, "expected %zu, got %zu", want, got);
    result(got == want, name, d);
}
static void write_file(const char *path, const char *text) {
    FILE *f = fopen(path, "w");
    fputs(text, f);
    fclose(f);
}
static void free_list(node *s, int free_elems) {
    while (s != NULL) { node *n = s->next; if (free_elems) free(s->elem); free(s); s = n; }
}

int main(int argc, char *argv[]) {
    const char *dir = argc > 1 ? argv[1] : ".";
    char path[1024];
    int a[3] = {1, 2, 3}, b = 7;

    /* init and length */
    check_len("length(NULL) is 0", NULL, 0);
    node *s1 = init1(&b);
    check_len("length(init1(...)) is 1", s1, 1);
    node *s2 = init2(a, a + 1);
    check_len("length(init2(...)) is 2", s2, 2);
    node *s3 = init3(a, a + 1, a + 2);
    check_len("length(init3(...)) is 3", s3, 3);
    result(s2 && s2->elem == a && s2->next && s2->next->elem == a + 1 && s2->next->next == NULL,
           "init2 stores elem1 then elem2 and ends with NULL", "the nodes, their elems or the final NULL are wrong");
    result(s3 && s3->elem == a && s3->next && s3->next->elem == a + 1 && s3->next->next && s3->next->next->elem == a + 2
           && s3->next->next->next == NULL,
           "init3 stores elem1, elem2, elem3 and ends with NULL", "the nodes, their elems or the final NULL are wrong");

    /* print */
    check_print("print of an empty sequence prints EMPTY", NULL, p_int, "EMPTY");
    check_print("print of one element", s1, p_int, "7");
    check_print("print of two elements", s2, p_int, "1, 2");
    check_print("print of three elements", s3, p_int, "1, 2, 3");

    /* deepcopy */
    result(deepcopy(NULL, c_int) == NULL, "deepcopy(NULL) returns NULL", "did not return NULL");
    node *c3 = deepcopy(s3, c_int);
    check_len("deepcopy keeps the length", c3, 3);
    check_print("deepcopy keeps the order", c3, p_int, "1, 2, 3");
    int fresh = 1;
    for (const node *x = s3, *y = c3; x && y; x = x->next, y = y->next)
        if (x == y || x->elem == y->elem) fresh = 0;
    result(fresh, "deepcopy makes new nodes and new elements", "a node or an elem pointer is shared with the original");
    a[1] = 100;
    check_print("changing the original does not change the copy", c3, p_int, "1, 2, 3");
    node *c1 = deepcopy(s1, c_int);
    check_print("deepcopy of one element", c1, p_int, "7");
    int fresh1 = !(c1 && (c1 == s1 || c1->elem == s1->elem));

    /* readfile */
    snprintf(path, sizeof path, "%s/strings.txt", dir);
    node *fr = readfile(path);
    check_len("readfile(strings.txt) reads 8 lines", fr, 8);
    check_print("readfile(strings.txt) strings have no newline", fr, p_str,
                "apple, banana, grape, mango, papaya, raspberry, strawberry, watermelon");
    result(readfile("no_such_file_here.txt") == NULL, "readfile of a missing file returns NULL", "did not return NULL");
    write_file(".a6_empty.txt", "");
    result(readfile(".a6_empty.txt") == NULL, "readfile of an empty file returns NULL", "did not return NULL");
    write_file(".a6_last.txt", "first\nlast");
    node *nl = readfile(".a6_last.txt");
    check_print("readfile keeps a last line that has no newline", nl, p_str, "first, last");
    char line64[70];
    memset(line64, 'x', 64); line64[64] = '\n'; line64[65] = '\0';
    char text[200];
    snprintf(text, sizeof text, "%sshort\n", line64);
    write_file(".a6_long.txt", text);
    node *lg = readfile(".a6_long.txt");
    line64[64] = '\0';
    char want[200];
    snprintf(want, sizeof want, "%s, short", line64);
    check_print("readfile handles a 64-character line", lg, p_str, want);
    remove(".a6_empty.txt"); remove(".a6_last.txt"); remove(".a6_long.txt");

    char *cs = copystr("hi");
    free(cs);
    free_list(s1, 0); free_list(s2, 0); free_list(s3, 0);
    free_list(c3, fresh); free_list(c1, fresh1); /* a shallow copy shares elems: never free those twice */ free_list(fr, 1); free_list(nl, 1); free_list(lg, 1);
    printf("SCORE %d %d\n", pass, total);
    return 0;
}
