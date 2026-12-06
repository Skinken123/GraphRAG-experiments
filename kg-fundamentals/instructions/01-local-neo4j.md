# 01 · Run your own Neo4j with Docker Compose

**Deliverable:** Your own `work/compose.yaml`, a persistent Neo4j Community instance, and a tiny Python connectivity check. Start with an empty graph, not the course's recommendations dataset.

1. On Windows, start Docker Desktop with Linux containers. Check `docker compose version` and `docker info`: the first checks the CLI, the second checks that it can reach the engine. On macOS or Linux, use a running Docker engine with Compose v2.
2. Read the official [standalone Compose guide](https://neo4j.com/docs/operations-manual/current/docker/docker-compose-standalone/) and [Docker image guide](https://neo4j.com/docs/operations-manual/current/docker/introduction/). Write your own Compose file for a **single Community service**. Pin a specific image tag (the official docs list `neo4j:2026.10.2` as a Community example). Map Browser/HTTP (container port **7474**) and Bolt (container port **7687**) to host ports bound to `127.0.0.1` only. Give `/data` a named volume. No plugins are needed.
3. Keep the password in a local, ignored `work/.env`; use a strong password. Have Compose set the container's `NEO4J_AUTH` from your local config, in `neo4j/<password>` format. A Compose `.env` enables substitution; it does not automatically pass its entries into the container. On an initialized volume, changing `NEO4J_AUTH` does **not** reset the database password.
4. From `kg-fundamentals/work/`, use `docker compose config --quiet` to validate the file and `docker compose up -d` to start it. Use `docker compose ps` and `docker compose logs` to check startup. Open `http://127.0.0.1:7474/` (adjust if you chose another host port), sign in, and run a query that returns a constant. Don't publish rendered Compose config if it includes your password.
5. In a Python virtual environment, install the `neo4j` driver. Use the [Python connection guide](https://neo4j.com/docs/python-manual/current/connect/) to read **your practice settings explicitly**, verify connectivity, run a read query against the `neo4j` database, and close the driver. If Python is on the host, its URI can be `bolt://127.0.0.1:7687`; Browser's HTTP port isn't the driver port. Avoid implicit `.env` discovery that might pick up the course credentials.

## Checks

- Browser and Python reach the same local database. Confirm that you're not connected to your course instance.
- Put a disposable marker in your local graph. Bring the Compose stack down **without** removing its volume and bring it back up. The marker should still be there. Remove the marker afterward. Don't use `docker compose down -v` unless you intentionally want to destroy the data in that Compose project's volumes.
- If a host port is already taken, use a different host port and update your connection settings; keep the corresponding container port unchanged.

**If stuck:** Which layer fails first: Docker engine, container startup, HTTP, Bolt, authentication, or database selection? Bring the first failing check and its redacted error.
