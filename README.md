# SEA | University Entrepreneurship & AI Networking Platform

A full-stack platform connecting university students and entrepreneurship clubs through multilingual semantic search, hybrid recommendations and community analytics.

## Features

- Student and entrepreneurship club applications
- PostgreSQL database integration
- User registration and authentication
- Role-based administration and account approval
- Consent-based profile visibility and contact sharing
- Community analytics dashboard
- Hybrid AI-powered profile recommendations

## AI Recommendation Engine

SEA combines TF-IDF lexical similarity (30%) with multilingual Transformer embeddings (70%). The pretrained paraphrase-multilingual-MiniLM-L12-v2 model generates 384-dimensional vectors. Cosine similarity is used to rank relevant profiles.

## Technology Stack

- Python 3.12
- Flask, Flask-Login and Flask-WTF
- PostgreSQL and psycopg2
- Pandas and NumPy
- Scikit-learn
- PyTorch and Sentence Transformers
- HTML, CSS and Jinja2

## Local Installation

1. Create a Python 3.12 environment.
2. Install dependencies with pip install -r requirements.txt.
3. Create a PostgreSQL database named sea_database and import schema.sql using a compatible PostgreSQL client.
4. Copy .env.example to .env and configure your own credentials and secret key.
5. Run python -m flask --app app run --port 5004.
6. Open http://127.0.0.1:5004.

## Privacy and Security

Database credentials are managed through environment variables. Passwords are hashed. Administrative routes are restricted. Personal contact information is subject to consent and access permissions.

## Project Status

Functional local prototype developed from a hackathon project. Production deployment, comprehensive security testing and formal recommendation quality evaluation remain pending.
