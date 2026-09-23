# Head-48 verification run

Status: complete; independent replay passed.

## Declared computation

- Source: `code/verify_head48.cpp`
- Downloaded source SHA-256:
  `d51c78245e6bbceebc5103bb20f22648c7054c1c2b9b506afc0c95a117c11a20`
- Compiler: Apple Clang 17, `-O3 -std=c++17`
- Domain: $x=71106568281083+i2^{48}$, $0\le i<2^{27}$
- Predicate: every root reaches $65C_x(N)-41N\le0$ by $N\le482$
- Modes: affine initialization and direct root iteration
- Session: `ia-ar02-head48`

## Commands

```bash
clang++ -O3 -std=c++17 verify_head48.cpp -o verify_head48
./verify_head48 affine
./verify_head48
```

The actual run used [`code/run.zsh`](code/run.zsh) in a detached screen session
with five-second heartbeat logging. The wrapper compiled the downloaded source
and ran affine then direct mode.

## Outcome

| Mode | Count | Maximum depth | Worst index | Time | Exit |
|---|---:|---:|---:|---:|---:|
| affine | 134,217,728 | 482 | 24,839,804 | 10 s | 0 |
| direct | 134,217,728 | 482 | 24,839,804 | 20 s | 0 |

Both stderr files were empty. The reproduced output hashes are:

```text
affine  4c0fd4fb50af6517da8a5029d054808ed6cfdad1c85ae2144db2d0d39272d76b
direct  45b8069870ed2639a763f49b4051a7bf73819f7a69c539a41606a5fa08025755
```

They equal the hashes of the supplied logs. The reproduced outputs are in
`evidence/`, together with the heartbeat log and status stream.

## Small independent checks

Standard-library Python replayed the complete common 59-bit panel and exact
shift-65 and shift-67 classes. Its rendered JSON matched the supplied Python
logs and corresponding data files exactly. These checks use a separate
arbitrary-precision implementation from the C++ code.
