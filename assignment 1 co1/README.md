# CSA0408 Assignment 1 (CO1): Smart Metro Rail Network OS Design

- Name: <your name>
- Register number: <your register number>
- Compiler: <output of `gcc --version`>
- Linux: <output of `lsb_release -d` and `uname -r`> (Ubuntu or WSL)

## Build flags
`gcc -std=c11 -Wall -Wextra file.c -o file` (add `-pthread` for `task06_bench.c`).

## How to run
- Task 05: compile and run `task05_count.c`; compare with `task05_stdio.c` and the 8-byte/4096-byte buffer variants.
- Task 06: compile and run `task06_jobs.c`, `task06_zombie.c`, and `task06_bench.c`.
- Task 09: compile and run `task09_amat.c` and `task09_sensitivity.c`.
- Task 10: run `./run_measurements.sh 2>&1 | tee results.txt` from the Task10 directory.

Fill in your name, register number, environment details, results, and the task summaries after running the experiments.
