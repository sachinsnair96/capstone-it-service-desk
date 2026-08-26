resource "random_password" "db" {
  length  = 24
  special = false
}

resource "aws_secretsmanager_secret" "database" {
  name                    = "${var.project_name}/database"
  recovery_window_in_days = 0

  tags = {
    Name        = "${var.project_name}-database-secret"
    Environment = var.environment
    Project     = var.project_name
  }
}

resource "aws_secretsmanager_secret_version" "database" {
  secret_id = aws_secretsmanager_secret.database.id

  secret_string = "postgresql://servicedesk:${random_password.db.result}@${aws_db_instance.postgres.address}:5432/servicedesk"
}
