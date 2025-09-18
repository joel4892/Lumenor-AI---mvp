🚀 Vision

Lumenor AI provides high-fidelity synthetic datasets and privacy-preserved pipelines for enterprises in highly regulated industries (fintech, healthcare, biotech, AV/robotics). Our mission is to make compliant data infrastructure the invisible backbone of AI adoption.


---

📂 Repo Structure (MVP)

lumenor-mvp/
│── app/
│   │── main.py          # FastAPI entrypoint
│   │── routers/
│   │   │── data.py      # API routes (upload, generate, download)
│   │── services/
│   │   │── synth.py     # Synthetic data generator logic
│   │── utils/
│   │   │── storage.py   # File handling (local/S3)
│── tests/
│   │── test_api.py      # Unit tests
│── storage/             # Temporary uploaded/generated files
│── requirements.txt
│── Dockerfile
│── README.md


---

🛠️ Tech Stack

API: FastAPI

Data: Pandas, SDV (Synthetic Data Vault)

Infra: AWS S3 (or local storage for MVP)

Containerization: Docker



---

⚡ Features (MVP Scope)

Upload CSV dataset.

Generate synthetic dataset (via CTGAN or Gaussian Copula).

Download synthetic dataset.

Configurable fidelity levels (low/medium/high).



---

🧪 Example Flow

1. POST /data/upload → upload CSV (e.g., patient records, financial transactions).


2. POST /data/generate → generate synthetic dataset.


3. GET /data/download/{file_id} → download result.




---

📈 Roadmap

Phase 1 (Weeks 0–4)

Basic pipeline: upload → generate → download.

Local CSV support only.


Phase 2 (Month 2)

Add QC metrics (fidelity, privacy checks).

Human-in-the-loop review dashboard.


Phase 3 (Months 3–6)

Compliance presets (GDPR/HIPAA).

Multi-format support (CSV, JSON, Parquet).

Enterprise features: encryption, audit logs, auth.



---

🧑‍💻 How to Run (Local)

pip install -r requirements.txt
uvicorn app.main:app --reload

API docs available at:
👉 http://127.0.0.1:8000/docs


---

🐳 How to Run (Docker)

docker build -t lumenor-mvp .
docker run -p 8000:8000 lumenor-mvp


---

📊 Test Datasets

synthetic_patient_data.csv

enhanced_synthetic_patient_data.csv
(used for internal MVP testing)
