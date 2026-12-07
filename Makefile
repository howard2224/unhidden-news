# Unhidden News: one command for a cold AI. See AGENTS.md.
.PHONY: setup preflight test status handoff

setup:        ## install, preflight, offline tests, handoff
	bash scripts/setup.sh

preflight:    ## check Python, config files, branches, social lanes
	python3 pipeline/handoff.py preflight

test:         ## offline tests
	PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s pipeline/tests

status:       ## print the handoff summary
	python3 pipeline/handoff.py status

handoff:      ## write handoff.json to the pipeline-state branch
	python3 pipeline/handoff.py write --push
