.PHONY: install test verify render-diagrams check-publish

PYTHON ?= python3

install:
	$(PYTHON) -m pip install -e ".[development]"

test:
	$(PYTHON) -m pytest -v

render-diagrams:
	open-contract-verifier render-diagrams \
		--asn1 contracts/MainframeClosedSystemContracts.asn \
		--topology contracts/system_topology_35_nodes.xml \
		--output-dir docs/architecture

verify: test
	open-contract-verifier check-all \
		--contracts-dir contracts \
		--diagrams-dir docs/architecture \
		--check-diagrams
	open-contract-verifier check-publish-readiness --repo-root .
