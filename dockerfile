FROM python:3.14-slim
WORKDIR /app
COPY pyproject.toml .
COPY uv.lock . 
RUN pip install uv
RUN uv sync

COPY . .
EXPOSE 8000
CMD [ "uv","run","python", "manage.py", "runserver", "0.0.0.0:8000"]