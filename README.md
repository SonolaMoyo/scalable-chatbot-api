# Scalable Chatbot API

## Project Overview

This project is a scalable, production-ready Chatbot API built with **FastAPI**. It serves as a backend for conversational AI applications, integrating seamlessly with **Azure OpenAI** services to provide intelligent responses.

The application is designed with modularity and scalability in mind, separating concerns into API routes, business logic services, and data schemas. It includes a simple web-based chat interface for testing and demonstration purposes.

## Key Features

- **FastAPI Framework**: High-performance, easy-to-learn, fast-to-code, ready-for-production web framework.
- **Azure OpenAI Integration**: profound integration with Azure OpenAI for generating intelligent chat responses.
- **Structured API**: Cleanly organized API endpoints for chat, health checks, and configuration management.
- **Configuration Management**: Uses `pydantic-settings` for robust environment variable management.
- **Web Interface**: Includes a Jinja2-based web UI for immediate interaction and testing.
- **Extensible Architecture**: Ready for expansion with LangChain or other AI orchestration libraries.

## Project Structure

```
.
├── app
│   ├── api
│   │   ├── routes.py           # API endpoints
│   ├── core                    # (Implicit) Core application settings
│   ├── schemas
│   │   ├── chat.py             # Pydantic models for chat requests/responses
│   ├── services
│   │   ├── chat_service.py     # Business logic for Azure OpenAI interaction
│   ├── templates
│   │   └── index.html          # Web UI template
│   ├── config.py               # Application configuration
│   └── main.py                 # Application entry point
├── flask_app.py                # Wrapper for running the app (legacy/alternate entry)
├── requirements.txt            # Python dependencies
└── README.md                   # Project documentation
```

## Prerequisites

- Python 3.8+
- An Azure OpenAI API Key and Endpoint

## Installation

1.  **Clone the repository:**

    ```bash
    git clone <repository_url>
    cd scalable-chatbot-api
    ```

2.  **Create a virtual environment (recommended):**

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\\Scripts\\activate
    ```

3.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

## Configuration

The application requires the following environment variables. You can set them in a `.env` file in the root directory:

```env
AZURE_OPENAI_API_KEY=your_api_key_here
AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com
AZURE_OPENAI_API_VERSION=2024-06-01
AZURE_DEPLOYMENT=gpt-4o-mini
```

_Note: You can also configure the API key through the web UI._

## Running the Application

To start the server, run:

```bash
uvicorn app.main:app --reload
```

or use the provided Python script:

```bash
python flask_app.py
```

The API will be available at `http://localhost:8000`.

## API Endpoints

- `GET /`: access the web-based chat interface.
- `POST /chat`: Send a message to the chatbot.
  - Payload: `{"message": "Hello, world!"}`
- `POST /save_key`: Save the Azure OpenAI API key.
- `GET /health`: Check the API health status.
- `docs`: Interactive API documentation (Swagger UI) available at `http://localhost:8000/docs`.

## Development

This project follows a service-oriented architecture.

- **Routes**: Defined in `app/api/routes.py`, handling HTTP requests and responses.
- **Services**: Logic resides in `app/services/`, keeping routes clean. `ChatService` handles AI interactions.
- **Schemas**: Data validation models are in `app/schemas/`.

## License

[MIT License](LICENSE)
