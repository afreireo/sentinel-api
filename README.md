# Sentinel - Passive Security Auditor

Sentinel is a containerized OSINT microservice designed to perform passive security audits on web applications. It analyzes HTTP response headers and SSL/TLS configurations to assess the security posture of a target URL without aggressive probing or active exploitation.

This tool is designed for developers, penetration testers, and system administrators who need a quick, automated assessment of a web server's defensive configuration.

## Key Features

* **Security Header Analysis:** Checks for the presence and configuration of critical headers including HSTS, Content-Security-Policy (CSP), X-Frame-Options, X-Content-Type-Options, and Referrer-Policy.
* **SSL/TLS Verification:** Validates the SSL certificate chain, expiration date, and issuer information.
* **Algorithmic Scoring:** Generates a security grade (A through F) and a numerical score (0-100) based on industry best practices (OWASP).
* **Evasion Mechanisms:** Implements User-Agent rotation to simulate legitimate browser traffic and avoid basic bot detection.
* **RESTful API:** Provides a clean JSON interface for integration with CI/CD pipelines or other dashboards.
* **Dockerized:** Fully containerized for consistent deployment across any infrastructure.

## Tech Stack

* **Language:** Python 3.10
* **Framework:** FastAPI
* **Runtime:** Docker / Uvicorn
* **Networking:** Standard Python `socket` and `ssl` libraries (minimal external dependencies)

## Installation & Deployment

### Prerequisites

* Docker Engine
* Git

### Option A: Docker Deployment (Recommended)

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/afreireo/sentinel-api.git](https://github.com/afreireo/sentinel-api.git)
    cd sentinel-api
    ```

2.  **Build the image:**
    ```bash
    docker build -t sentinel-api .
    ```

3.  **Run the container:**
    The following command runs the service on port 8000.
    ```bash
    docker run -d -p 8000:8000 --name sentinel sentinel-api
    ```

### Option B: Local Development

1.  **Clone and enter directory:**
    ```bash
    git clone [https://github.com/afreireo/sentinel-api.git](https://github.com/afreireo/sentinel-api.git)
    cd sentinel-api
    ```

2.  **Create a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use: venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the server:**
    ```bash
    uvicorn main:app --reload
    ```

## API Documentation

Once the service is running, interactive Swagger/OpenAPI documentation is available at:
`http://localhost:8000/docs`

### Endpoints

#### 1. Health Check
**GET** `/`

Returns the operational status of the API.

#### 2. Scan Target
**POST** `/scan`

Initiates a passive scan of the provided URL.

**Request Body:**

```json
{
  "url": "[https://example.com](https://example.com)"
}
```

### Response example

```json
{
  "target": "[https://example.com](https://example.com)",
  "headers_analysis": {
    "grade": "B",
    "score": 75,
    "headers_present": {
      "Strict-Transport-Security": true,
      "Content-Security-Policy": false,
      "X-Frame-Options": true,
      "X-Content-Type-Options": true,
      "Referrer-Policy": false
    },
    "missing": [
      "Content-Security-Policy",
      "Referrer-Policy"
    ]
  },
  "ssl_analysis": {
    "valid": true,
    "issuer": {
      "commonName": "R3",
      "organizationName": "Let's Encrypt",
      "countryName": "US"
    },
    "expires": "2025-12-31T23:59:59",
    "version": 3
  }
}
```

### License

This project is licensed under the MIT License. See the LICENSE file for details
