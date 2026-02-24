COMPONENTIZE_PY := .venv/bin/componentize-py
WIT_DEPS := \
	-d wit/common/proposals/clocks/wit-0.3.0-draft \
	-d wit/common/proposals/random/wit-0.3.0-draft \
	-d wit/common/proposals/filesystem/wit-0.3.0-draft \
	-d wit/common/proposals/io/wit \
	-d wit/common/proposals/sockets/wit-0.3.0-draft \
	-d wit/common/proposals/cli/wit-0.3.0-draft \
	-d wit/common/proposals/http/wit-0.3.0-draft \
	-d wit/evaluators
WORLD := local:evaluators/evaluators@0.1.0
WORLD_MODULE := evaluation_metrics
BINDINGS_OUT := generated/evaluators
COMPONENT_OUT := dist/evaluators.wasm

.PHONY: bindings componentize

bindings:
	rm -rf $(BINDINGS_OUT)
	mkdir -p $(BINDINGS_OUT)
	$(COMPONENTIZE_PY) $(WIT_DEPS) -w $(WORLD) --world-module $(WORLD_MODULE) bindings $(BINDINGS_OUT)

componentize: bindings
	mkdir -p dist
	$(COMPONENTIZE_PY) $(WIT_DEPS) -w $(WORLD) --world-module $(WORLD_MODULE) componentize main -p . -p $(BINDINGS_OUT) -o $(COMPONENT_OUT)
