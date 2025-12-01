# Try to read existing RG first
data "azurerm_resource_group" "existing" {
  name = var.resource_group
}

# Create RG only if it does not exist
resource "azurerm_resource_group" "test" {
  count    = length(data.azurerm_resource_group.existing.*.name) == 0 ? 1 : 0
  name     = var.resource_group
  location = var.location

  lifecycle {
    prevent_destroy = true
  }
}
