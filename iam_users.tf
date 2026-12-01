resource "aws_iam_user" "users" {
  for_each = { for user in local.user_json.users : user.name => user }
  name     = each.value.name
  tags = {
    Tenant = each.value.tenant
  }
}
