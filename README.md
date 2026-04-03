# Job Quest

A full-stack job application tracker built with Django REST Framework and React, featuring a PostgreSQL database and a Dockerized monorepo architecture. 

## About The Project

Job Quest helps you land your next opportunity by allowing you to easily track the status of all your job applications, interviews, and offers in one place. By leveraging a robust backend and an interactive frontend, it streamlines your job hunt process and ensures you never drop the ball on a follow-up.

## Technologies Used

* **Backend:** 
  - Django & Django REST Framework
  - Python
* **Frontend:** 
  - React.js (planned)
* **Database:** 
  - PostgreSQL
* **Infrastructure:** 
  - Docker & Docker Compose
* **Tooling:** 
  - `uv` for Python package management

## Project Structure

This project follows a monorepo architecture containing both the backend and frontend in their respective directories:

```text
job-quest/
├── backend/       # Django REST Framework application (API)
├── frontend/      # React application (UI) [To Be Created]
└── docker-compose.yml
```

## Getting Started

### Prerequisites

* [Docker Desktop](https://www.docker.com/products/docker-desktop) installed on your machine.
* Git installed.

### Local Development

With Docker and Docker Compose configured at the root, you can spin up the entire stack seamlessly. 

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/job-quest.git
   cd job-quest
   ```

2. Build and start the services using Docker Compose:
   ```bash
   cd backend
   docker compose up --build
   ```
   *(Note: A root-level docker-compose configuration will eventually manage both frontend and backend seamlessly).*

3. The backend API should now be accessible at `http://localhost:8000/`.

## Contributing

Contributions are what make the open-source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

### Guidelines

1. **Fork the Project**
2. **Create your Feature Branch:** `git checkout -b feature/AmazingFeature`
3. **Commit your Changes:** `git commit -m 'Add some AmazingFeature'`
4. **Push to the Branch:** `git push origin feature/AmazingFeature`
5. **Open a Pull Request**

### Code Standards

- **Backend:** We use standard Python formatting tools (managed via `uv`), please ensure your code follows `PEP 8` and tests pass before opening a PR. Tests can be run via: `python manage.py test`.
- **Frontend:** Follow React best practices, use Prettier for code formatting, and ESLint for static analysis.

## License

Distributed under the Apache 2.0 License. See `LICENSE` for more information.
