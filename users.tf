locals {
  user_json = jsondecode(file("${path.module}/users.json"))
}
