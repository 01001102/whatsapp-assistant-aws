#!/bin/bash
set -e

echo "Deploy Assistente WhatsApp IA"

# Verificar arquivos
[ ! -f "terraform.tfvars" ] && echo "Configure terraform.tfvars primeiro" && exit 1

# Deploy
echo "Inicializando..."
terraform init -upgrade

echo "Aplicando..."
terraform apply -auto-approve

echo ""
echo "Deploy concluído!"
echo "URL do Webhook:"
terraform output -raw webhook_url
echo ""
echo "Configure esta URL no WhatsApp Business API"