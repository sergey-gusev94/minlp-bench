# `make report` generates the tables and builds report/build/main.pdf, report/build/theory.pdf and
# report/build/roadmap.pdf. main.tex comes first, because theory.tex reads its labels from build/main.aux.
# It fails on an undefined citation or reference, a multiply defined label, or when a log cannot be read.
.PHONY: report clean

report:
	python3 ../tools/tables.py
	latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build main.tex theory.tex roadmap.tex
	@grep -E "(Citation|Reference) .* undefined|There were undefined|multiply.defined" build/main.log build/theory.log build/roadmap.log; test $$? -eq 1

clean:
	rm -rf build generated
