
FROM python:3.12-slim

# Create a dedicated non-root user
RUN useradd --create-home --shell /bin/bash appuser

# Set application directory
WORKDIR /app

# Copy application script
COPY scripts/validate_csv.py ./scripts/validate_csv.py

# Copy data directories
COPY data/ ./data/

# Set environment configuration
ENV INPUT_FILE=data/working/working-output.csv
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Give the application user ownership
RUN chown -R appuser:appuser /app

# Switch to non-root user
USER appuser

# Run CSV validator
CMD ["python", "scripts/validate_csv.py"]
