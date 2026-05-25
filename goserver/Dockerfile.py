FROM debian:stable-slim

# Update package list
RUN apt-get update

# Install Python
RUN apt-get install -y python3

# Copy code into image
COPY main.py main.py
COPY books/ books/

# Run script
CMD ["python3", "main.py"]