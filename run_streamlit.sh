# Activate virtual environment
source .venv/bin/activate

echo "=== Starting Streamlit frontend ==="
streamlit run src/streamlit_app.py --server.port 8501 --server.address 0.0.0.0