.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1466 --version
test:
	PYTHONPATH=src python3 -m unittest discover -s tests -v
demo:
	./bin/ara1466 demo
grafico:
	./bin/ara1466 grafico assets/grafico.svg
serve:
	./bin/ara1466 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1466 grafico /tmp/ara1466-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1466-grafico-check.svg
	./bin/ara1466 demo > /dev/null
	./bin/ara1466 plan exemplo/profile.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
