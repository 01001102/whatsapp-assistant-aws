output "webhook_url" {
  description = "URL do webhook para configurar no WhatsApp"
  value       = "${aws_api_gateway_deployment.api_deployment.invoke_url}/webhook"
}

output "s3_bucket_name" {
  description = "Nome do bucket S3 para mídia"
  value       = aws_s3_bucket.media_bucket.bucket
}

output "dynamodb_table_name" {
  description = "Nome da tabela DynamoDB"
  value       = aws_dynamodb_table.messages.name
}