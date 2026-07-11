# dynamo/log-report — Terminal-Bench 2 (Harbor) task

A repaired Harbor task: parse an Apache-style access log into a small JSON
summary report (`total_requests`, `unique_ips`, `top_path`).

## Layout

```
task.toml               # Harbor task config (artifacts, metadata, env, timeouts)
instruction.md          # Agent instructions with numbered success criteria
environment/
  Dockerfile            # Base image pinned by @sha256 digest; verifier deps baked in
  access.log            # Fixed input log
solution/
  solve.sh, solve.py    # Oracle solution
tests/
  test.sh               # Runs pytest, writes /logs/verifier/{ctrf.json,reward.txt}
  test_outputs.py       # One test per instruction success criterion
```

## Run

```bash
harbor run -p log-report -a oracle    # reference solution  -> reward 1
harbor run -p log-report --agent nop  # no-op agent         -> reward 0
```
