# Order Buddy

A small Flask app for Demo Company's online ordering — a server-rendered web storefront backed by a JSON API under `/api`. The
base version runs on an in-memory store, so it starts with no external
dependencies, and deploys to Azure App Service with one command. Later stages
add a managed database, configuration, secrets, and telemetry.

## Endpoints

| Method | Path | Purpose |
|--------|------|---------|
| GET | `/` | Web storefront — the product catalog |
| GET, POST | `/order` | Web storefront — place an order |
| GET | `/orders` | Web storefront — the placed orders |
| GET | `/api` | Service metadata and the list of available endpoints |
| GET | `/health` | Liveness payload for probes and smoke tests |
| GET | `/api/products` | List the product catalog |
| GET | `/api/products/<id>` | Fetch a single product |
| GET | `/api/orders` | List orders |
| GET | `/api/orders/<id>` | Fetch a single order |
| POST | `/api/orders` | Validate, price, and create an order |

## Project layout

```
app.py                  # WSGI entrypoint: gunicorn app:app
order_buddy/
  __init__.py           # create_app() application factory
  config.py             # app name and version
  store.py              # in-memory products and orders store
  pricing.py            # order pricing (extracted to a package later)
  validation.py         # order payload validation (extracted later)
  api/
    __init__.py
    health.py           # /health
    products.py         # /api/products
    orders.py           # /api/orders
tests/                  # pytest suite (Flask test client)
pyproject.toml          # project metadata, ruff and pytest config
requirements.txt        # runtime dependencies
requirements-dev.txt    # runtime plus test and lint tools
Dockerfile              # python:3.12-slim container image
infra/
  main.bicep            # minimal App Service (plan + Linux web app)
  main.json             # compiled ARM template
deploy.sh               # one-command provision + deploy to Azure
```

## Deploy to Azure

The app runs only in Azure — there is no local run step. `deploy.sh` provisions a
minimal App Service from `infra/main.bicep` and ships the code; App Service installs
`requirements.txt`, builds the app in the cloud, and serves it with gunicorn
(`app:app`).

```bash
az login
./deploy.sh
# ==> Done. Order Buddy is live at: https://ob-lab-order-buddy-<suffix>.azurewebsites.net
```

Override the region or resource group if needed:

```bash
LOCATION=eastus RESOURCE_GROUP=ob-lab-order-buddy-rg ./deploy.sh
```

Tear down when you are done to avoid charges:

```bash
az group delete --name ob-lab-order-buddy-rg --yes --no-wait
```

## Try it

Against the live host the deploy prints:

```bash
URL=https://ob-lab-order-buddy-<suffix>.azurewebsites.net

curl -s "$URL/health"
# {"status": "ok", "version": "0.1.0"}

curl -s -X POST "$URL/api/orders" \
  -H "Content-Type: application/json" \
  -d '{"items": [{"product_id": 1, "quantity": 2}]}'
```

## Quality checks

The repo ships ruff config and a `pytest` suite (`pyproject.toml`, `tests/`). They are
not run here — the CI pipeline added in a later section runs `ruff check`, `ruff format
--check`, and `pytest` in the cloud.

## Container

`Dockerfile` builds the `python:3.12-slim` image. The base app deploys from source; the
image is built and published to Azure Container Registry in the package-management
section, so there is no local container step.
