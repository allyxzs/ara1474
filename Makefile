.PHONY: build test demo grafico serve assets check clean
build:
	python3 -m compileall -q src
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1474 demo
grafico:
	./bin/ara1474 grafico assets/grafico.svg
serve:
	./bin/ara1474 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1474 grafico /tmp/ara1474-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1474-grafico-check.svg
	./bin/ara1474 demo > /dev/null
	./bin/ara1474 atlas exemplo/clusters.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
