#!/bin/bash
set -e
F="-std=c11 -Wall -Wextra -O0"
for p in filesizes syscall_loop func_loop fork1000 vdso; do
  gcc $F task10_$p.c -o $p
done
yes "train 12 arrived at platform 2" | head -c 4096    > f4k.log
yes "train 12 arrived at platform 2" | head -c 65536   > f64k.log
yes "train 12 arrived at platform 2" | head -c 1048576 > f1m.log
echo "== strace -c : read() calls by file size and buffer size =="
for f in f4k.log f64k.log f1m.log; do
  for b in 8 64 4096; do
    ./filesizes $f $b
    strace -c -e trace=read ./filesizes $f $b 2>&1 >/dev/null | grep -E ' read$'
  done
done
echo "== time: 1,000,000 getpid system calls =="; time ./syscall_loop
echo "== time: 1,000,000 ordinary function calls =="; time ./func_loop
echo "== fork 1000 =="; ./fork1000
echo "== vDSO comparison =="; ./vdso
