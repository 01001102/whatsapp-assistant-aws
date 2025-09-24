variable "aws_region" {
  description = "Região AWS para deploy"
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Nome do projeto"
  type        = string
  default     = "whatsapp-ai-assistant"
}

variable "whatsapp_token" {
  description = "Token de acesso do WhatsApp Business API"
  type        = string
  sensitive   = true
}

variable "whatsapp_verify_token" {
  description = "Token de verificação do webhook WhatsApp"
  type        = string
  default     = "meu_token_verificacao"
}