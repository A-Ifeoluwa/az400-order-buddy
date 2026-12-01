#!/usr/bin/env bash
# Provision a minimal Azure App Service and deploy the Order Buddy to it.
#
# One command, no pipeline. The Azure CLI provisions the infrastructure from
# Bicep, then pushes the application code. Later sections replace this manual
# deploy with a governed CI/CD pipeline; this script is the starting point the
# automation grows out of.
set -euo pipefail

LOCATION="${LOCATION:-westeurope}"
RESOURCE_GROUP="${RESOURCE_GROUP:-ob-lab-order-buddy-rg}"
DEPLOYMENT_NAME="order-buddy-base"

echo "==> Creating resource group '${RESOURCE_GROUP}' in ${LOCATION}"
az group create --name "$RESOURCE_GROUP" --location "$LOCATION" --output none

echo "==> Provisioning the App Service from infra/main.bicep"
az deployment group create \
  --resource-group "$RESOURCE_GROUP" \
  --name "$DEPLOYMENT_NAME" \
  --template-file infra/main.bicep \
  --output none

WEBAPP_NAME=$(az deployment group show \
  --resource-group "$RESOURCE_GROUP" --name "$DEPLOYMENT_NAME" \
  --query properties.outputs.webAppName.value --output tsv)
WEBAPP_URL=$(az deployment group show \
  --resource-group "$RESOURCE_GROUP" --name "$DEPLOYMENT_NAME" \
  --query properties.outputs.webAppUrl.value --output tsv)

echo "==> Packaging the application"
PACKAGE="$(mktemp -d)/app.zip"
zip -r -q "$PACKAGE" . -x '.git/*' '.venv/*' '*/__pycache__/*' 'tests/*' 'infra/*' 'deploy.sh'

echo "==> Deploying to '${WEBAPP_NAME}'"
az webapp deploy \
  --resource-group "$RESOURCE_GROUP" \
  --name "$WEBAPP_NAME" \
  --src-path "$PACKAGE" \
  --type zip \
  --output none

echo "==> Done. Order Buddy is live at: ${WEBAPP_URL}"
