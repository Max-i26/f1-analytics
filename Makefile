.PHONY: install fetch prepare run test viz

install:
	pip install -r requirements.txt

fetch:
	python scripts/fetch_laps.py

prepare:
	python scripts/prepare_data.py

run:
	streamlit run app/Home.py

test:
	pytest tests/ -v

viz:
	python scripts/visualize.py
