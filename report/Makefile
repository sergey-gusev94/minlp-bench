# `make report` generates the tables and builds report/build/main.pdf.
.PHONY: report clean

report:
	python3 ../tools/tables.py
	latexmk -pdf -outdir=build main.tex

clean:
	rm -rf build generated
