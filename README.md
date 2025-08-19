# Basic Microservices Project with FastAPI

A minimal microservices project using FastAPI and Docker, consisting of an auth service and a task service.

## Project Structure
- **auth_service**: Handles user CRUD operations (create, read, update, delete) with SQLite storage and JWT authentication.
- **task_service**: Manages task CRUD operations with SQLite storage, validating users via the auth service.

## Prerequisites
- Docker
- Docker Compose

## Setup Instructions
1. Create the directory structure as shown above.
2. Save each file with the provided content.
3. Ensure the `auth_service` and `task_service` directories do not contain `auth.db` or `tasks.db` folders. If they do, delete them.
4. Run `docker-compose up --build` to build and start the services.
5. Access the services:
   - Auth Service: `http://localhost:8000/docs`
   - Task Service: `http://localhost:8001/docs`

## Hot-Reloading
- The services are configured with hot-reloading. Changes to Python files in `auth_service/app` or `task_service/app` are automatically reflected in the running containers.
- Edit any `.py` file, save it, and refresh the browser to see changes.

## Usage
1. Use the auth service to manage users:
   - Create: POST `/users/` with `{"username": "testuser", "password": "testpass"}`.
   - Login: POST `/token` with `{"username": "testuser", "password": "testpass"}` to get a JWT token.
   - List: GET `/users/` (requires JWT token).
   - Read: GET `/users/{username}` (requires JWT token).
   - Update: PUT `/users/{username}` with `{"username": "testuser", "password": "newpass"}` (requires JWT token).
   - Delete: DELETE `/users/{username}` (requires JWT token).
2. Use the task service to manage tasks:
   - Create: POST `/tasks/` with `{"title": "Task 1", "description": "Do something", "username": "testuser"}` (requires JWT token).
   - List: GET `/tasks/` (requires JWT token).
   - Read: GET `/tasks/{task_id}` (requires JWT token).
   - Update: PUT `/tasks/{task_id}` with `{"title": "Updated Task", "description": "Updated desc", "username": "testuser"}` (requires JWT token).
   - Delete: DELETE `/tasks/{task_id}` (requires JWT token).

## Testing
- Use the FastAPI Swagger UI (`/docs`) for each service to test endpoints.
- Example flow:
  1. POST `/users/` on auth service to create a user.
  2. POST `/token` on auth service to get a JWT token.
  3. Use the token in the Authorization header (`Bearer <token>`) for auth and task endpoints.
  4. POST `/tasks/` on task service to create a task.
  5. GET `/tasks/` or `/tasks/{task_id}` to retrieve tasks.
  6. PUT `/tasks/{task_id}` to update a task.
  7. DELETE `/tasks/{task_id}` to remove a task.

## Notes
- The SQLite database (`auth.db`) is persisted in the `auth_service/data` directory.
- The SQLite database (`tasks.db`) is persisted in the `task_service/data` directory.
- Passwords are hashed using bcrypt for security.
- Replace `SECRET_KEY` in `auth_service/app/auth.py` and `task_service/app/auth.py` with a secure key (e.g., generate with `openssl rand -hex 32`).

## Troubleshooting
- **Database Issue (auth.db or tasks.db as a folder)**:
  - Delete the `auth_service/data/auth.db` or `task_service/data/tasks.db` folder if it exists.
  - Ensure the volume mounts in `docker-compose.yml` are `./auth_service/data:/app/data` and `./task_service/data:/app/data`.
  - Check Docker logs with `docker-compose logs auth-service` or `docker-compose logs task-service` for database initialization errors.
- **Hot-Reloading**: Ensure volume mounts (`./auth_service/app:/app/app`, `./task_service/app:/app/app`) and `--reload` are set.
- **Permissions**: Ensure the `auth_service` and `task_service` directories are writable by Docker (e.g., `chmod -R 777 auth_service task_service` on Linux/Mac).

## Next Steps
- Enhance validation and error handling.
- Add additional features to tasks (e.g., due dates, priorities).