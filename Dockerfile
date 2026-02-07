FROM python:3.11
WORKDIR /app
RUN echo 'conscious'
COPY ./scripts/pyproject.toml ./scripts/poetry.lock ./
RUN pip install poetry
RUN poetry config virtualenvs.create false
RUN poetry config installer.max-workers 1
RUN pip install nltk

RUN ls -la
RUN cat pyproject.toml

RUN poetry install --no-root
RUN python -c "import nltk; nltk.download('punkt')"

# Add runtime debugging
CMD ["python3","chat.py"]


