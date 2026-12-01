.PHONY: test bench clean

test:
	PYTHONPATH=. pytest -q

bench:
	PYTHONPATH=. python3 scripts/bench_core.py

clean:
	rm -rf .pytest_cache __pycache__
