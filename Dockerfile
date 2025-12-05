# Dockerfile

FROM python:3.11-slim

WORKDIR /app

# Copy the application code
# Since all logic is now in calculator.py, we copy just that file and any other necessary files.
COPY calculator.py . 
# If you have requirements, uncomment the following:
# COPY requirements.txt .
# RUN pip install --no-cache-dir -r requirements.txt

# The CMD needs to execute the code. 
# We'll run the script directly, which assumes the 'if __name__ == "__main__":' block
# in calculator.py contains the logic to handle command-line arguments (sys.argv).
CMD ["python", "calculator.py"]
