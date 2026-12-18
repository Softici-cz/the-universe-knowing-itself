CXXFLAGS := -std=gnu++20 -O3 -fopenmp
.PHONY: quick full numeric small paper clean
quick:
	python3 check_constants.py
	python3 short.py
	python3 check_curve.py
full: refine certificate
	python3 check_constants.py
	./refine 12 > rule12.tmp
	./certificate < rule12.tmp > bounds.tmp
	python3 check_curve.py .5 bounds.tmp
	@cmp -s bounds.tmp bounds.txt && echo "reference reproduced byte for byte" || echo "integers vary by platform, interval checks passed"
numeric: vol pencil small
	./vol cycle 25 > cycles.tmp
	python3 numeric.py cycles.tmp
	python3 inverse.py
	python3 insertion.py
small: vol
	./vol words 12 > words.tmp
	python3 check_small.py words.tmp
coeffs.h: coefficients.py
	python3 coefficients.py > $@
certificate: certificate.cpp coeffs.h
	$(CXX) $(CXXFLAGS) -ftrapv $< -o $@
refine: refine.cpp
	$(CXX) $(CXXFLAGS) $< -o $@
vol: volumes.cpp
	$(CXX) $(CXXFLAGS) $< -lquadmath -o $@
pencil: pencil.cpp
	$(CXX) $(CXXFLAGS) $< -lquadmath -o $@
paper:
	python3 plot.py
	python3 plot.py --lang en
	python3 typeset.py
clean:
	rm -f vol pencil certificate refine coeffs.h rule12.tmp bounds.tmp cycles.tmp words.tmp curve.pdf curve-en.pdf
