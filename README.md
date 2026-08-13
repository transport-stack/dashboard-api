# TransOps Dashboard API

This repository contains the backend API for the TransOps Dashboard.

## Local Development (Without Docker)

1. **Clone the repository:**

    ```bash
    git clone https://github.com/transport-stack/dashboard-api.git
    cd dashboard-api
    ```

2. **Create and activate a virtual environment:**

    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3. **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

4. **Set up environment variables:**

    Create a `.env` file in the root directory of the project by copying the sample file.

    ```bash
    cp .env.sample .env
    ```

    Update the `.env` file with your specific configuration if needed.

5. **Run the development server:**

    ```bash
    python manage.py runserver
    ```

## Running with Docker

This is the recommended way to run the application for a consistent environment.

1. **Prerequisites:**

    * [Docker](https://docs.docker.com/get-docker/) must be installed and running.

2. **Set up environment variables:**

    Create a `.env` file from the sample. The container is configured to use this file.

    ```bash
    cp .env.sample .env
    ```

    **Important:** For production or a secure environment, make sure to set `DEBUG=False` inside your `.env` file.

3. **Build the Docker image:**

    ```bash
    docker build -t dashboard-api:latest .
    ```

4. **Run the Docker container:**

    This command will start the application container in detached mode and map port 8000.

    ```bash
    docker run -d -p 8000:8000 --name dashboard-api --env-file .env dashboard-api:latest
    ```

5. **Verify the application is running:**

    You can check the container logs to ensure everything started correctly.

    ```bash
    docker logs dashboard-api
    ```

    The API should now be accessible at `http://localhost:8000`.
