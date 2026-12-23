# Permutation Sort Atelier

> Scene: five numbers walk into a room and refuse to leave until they are in order.

## Structure
```
permutation-sort/
├── web/index.html                 HTML, CSS and JavaScript in one file
├── server/app.py                  Static host and JSON API
├── python/permutation_sort.py
├── typescript/permutationSort.ts
├── java/PermutationSort.java
└── README.md
```

## Run
| Part | Command |
|---|---|
| Site and API | `python server/app.py` |
| API call | `curl -X POST localhost:8000/api/sort -d '{"values":[3,1,2]}'` |
| TypeScript | `tsc --strict --target es2020 typescript/permutationSort.ts` |
| Java | `java java/PermutationSort.java` |

## Design choices
- Successors are generated in lexicographic order (Knuth's Algorithm L), in place, with O(1) extra space and no recursion. Heap's method and others are compared by Sedgewick (1977).
- `>=` and `<=` in the pivot search handle duplicate values correctly.
- The last permutation wraps to the first, so any starting order terminates.
- Worst case is O(n · n!) comparisons, so the page caps input at 8 and the API at 9. This is a teaching tool. Use the built-in sort in production.

## References
Gruber, H., Holzer, M., & Ruepp, O. (2007). Sorting the slow way: An analysis of perversely awful randomized sorting algorithms. In *Fun with algorithms* (pp. 183–197). Springer. https://doi.org/10.1007/978-3-540-72914-3_17

Knuth, D. E. (2011). *The art of computer programming: Vol. 4A. Combinatorial algorithms, Part 1*. Addison-Wesley.

Sedgewick, R. (1977). Permutation generation methods. *ACM Computing Surveys, 9*(2), 137–164. https://doi.org/10.1145/356689.356692
