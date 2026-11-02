# `make report` generates the tables and builds report/build/main.pdf and report/build/roadmap.pdf.
.PHONY: report clean

report:
	python3 ../tools/tables.py
	latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build main.tex roadmap.tex

clean:
	rm -rf build generated
