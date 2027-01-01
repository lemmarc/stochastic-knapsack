# Reproducing the comparison

The only machine-dependent assertion is [Lemma 7.1 and Appendix A](manuscript/manuscript.pdf). Either traversal plus the proof of its rejection rules is sufficient. The two runs below provide an implementation cross-check. Read [the verification guide](VERIFICATION.md) for the logical interface.

## Exact exclusion

Start in the directory containing this file. Use a POSIX shell, Clang with C++20 and C17 libraries, 64-bit long long, the signed `__int128` extension, assertions and the undefined-behavior sanitizer runtime. The reference toolchain is Apple Clang 21.0.0 (clang-2100.4.1.1) on arm64 macOS. No external solver, input data, network, random seed or floating-point mode is used. Inspect the two short sources before execution. The following commands leave binaries and output in a new private directory printed at the start.

~~~sh
set -eu
umask 077
shasum -a 256 -c verification/results/files.sha256
work=$(mktemp -d)
printf '%s\n' "$work"
export TMPDIR="$work"
flags="-O3 -fno-modules -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all"
clang++ -std=c++20 $flags -c verification/code/boxes.cpp -o "$work/boxes.o"
clang++ -fno-modules -fsanitize=undefined -fno-sanitize-recover=all "$work/boxes.o" -o "$work/boxes"
"$work/boxes" 43 > "$work/boxes.txt"
cmp verification/results/boxes.txt "$work/boxes.txt"
clang -std=c17 $flags -c verification/code/panels.c -o "$work/panels.o"
clang -fno-modules -fsanitize=undefined -fno-sanitize-recover=all "$work/panels.o" -o "$work/panels"
"$work/panels" > "$work/panels.txt"
cmp verification/results/panels.txt "$work/panels.txt"
~~~

Use exactly the string 43 for the first traversal. It encodes 4/3 as 84000000/63000000. The second has no input and fixes 400000000/300000000. Require exit zero, no sanitizer or assertion failures, no runtime diagnostics and exact agreement with each respective transcript. An interrupted, unresolved or mismatching run needs investigation. Do not compile with NDEBUG. The reference summaries are

~~~text
PASS L=84000000/63000000 visited=724655 depth=37 panels=112380908
PASS slope=400000000/300000000 nodes=721757 leaves=360879 depth=37 panels=136999072 tree_weight=288230376151711744/2^58
~~~

The first transcript includes the terminal histogram. The binary files can vary by platform. The proof uses the integer operations, traversal and output. To repeat the calculation independently, one can change scale or traversal when implementing Appendix A, retaining exact slope, all inequalities with safe rounding, complete child coverage and failure on undecided cells. Different partitions need not reproduce these counts.

## Reading and building the paper

Read [the article](manuscript/manuscript.pdf) and [the one-page summary](manuscript/summary.pdf). Compile in a fresh copy of the [source directory](manuscript/) with Tectonic 0.17.0 and its v33 TeX bundle available locally. Use a clean directory containing only the six TeX files and references.bib.

~~~sh
export TZ=UTC SOURCE_DATE_EPOCH=1798588800
tectonic --only-cached --untrusted manuscript.tex
tectonic --only-cached --untrusted summary.tex
~~~

The four included modules are comparison, replay, induction and exclusion. The article uses BibTeX with the plain style. The summary is independent. These commands reproduce the typeset content. PDF font search mappings may be added after compilation without changing the page images. Byte identity of a local PDF is unnecessary to check the mathematics.
