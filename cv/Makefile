# make          build main.tex -> main.pdf
# make acme     build acme.tex -> acme.pdf (any top-level .tex file)
# make clean    remove build files
.PHONY: all clean
all: main

%: %.tex cv.cls FORCE
	latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build $<
	cp build/$@.pdf $@.pdf

FORCE:

clean:
	rm -rf build
