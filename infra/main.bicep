@description('Azure region for the resources.')
param location string = resourceGroup().location

@description('Name suffix that keeps the web app globally unique.')
param nameSuffix string = uniqueString(resourceGroup().id)

@description('App Service plan SKU. B1 is the smallest tier that runs the app comfortably.')
param sku string = 'B1'

var planName = 'ob-lab-order-buddy-plan'
var webAppName = 'ob-lab-order-buddy-${nameSuffix}'

resource plan 'Microsoft.Web/serverfarms@2023-12-01' = {
  name: planName
  location: location
  kind: 'linux'
  sku: {
    name: sku
  }
  properties: {
    reserved: true
  }
}

resource webApp 'Microsoft.Web/sites@2023-12-01' = {
  name: webAppName
  location: location
  properties: {
    serverFarmId: plan.id
    httpsOnly: true
    siteConfig: {
      linuxFxVersion: 'PYTHON|3.12'
      appCommandLine: 'gunicorn --bind=0.0.0.0 --timeout 600 app:app'
      ftpsState: 'FtpsOnly'
      appSettings: [
        {
          name: 'SCM_DO_BUILD_DURING_DEPLOYMENT'
          value: 'true'
        }
      ]
    }
  }
}

output webAppName string = webApp.name
output webAppUrl string = 'https://${webApp.properties.defaultHostName}'
