DAY ?= $(shell date +%-d)
D   := $(shell printf %02d $(DAY))
K   ?=
UT  := uv run -m unittest
KF  := $(if $(K),-k $(K))

.PHONY: new run test test-all

new:      ; ./new-day.sh $(DAY)
run:      ; uv run days/day$(D).py
test:     ; $(UT) days/day$(D).py $(KF)
test-all: ; $(UT) discover -s days -p "day*.py" $(KF) -v
