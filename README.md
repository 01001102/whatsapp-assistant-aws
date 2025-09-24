# Assistente de IA Generativa para WhatsApp com AWS

## Sobre o Projeto

Esta solução permite criar um **assistente virtual inteligente** que funciona diretamente no WhatsApp, utilizando serviços AWS e IA generativa para processar diferentes tipos de conteúdo.

## Funcionalidades

### Conversas Naturais
- Responde perguntas em português brasileiro
- Mantém contexto da conversa
- Entende linguagem natural e gírias

### Processamento de Áudio
- Transcreve notas de voz automaticamente
- Responde ao conteúdo transcrito
- Suporte a múltiplos idiomas

### Análise de Imagens
- Descreve fotos enviadas
- Identifica objetos, pessoas, textos
- Responde perguntas sobre imagens

### Processamento de Documentos
- Extrai informações de PDFs
- Resume documentos
- Responde perguntas sobre o conteúdo

## Casos de Uso

- **Atendimento ao Cliente**: Resposta automática 24/7
- **Suporte Técnico**: Diagnóstico inicial de problemas
- **Educação**: Tutor virtual para estudantes
- **Vendas**: Qualificação de leads e informações de produtos
- **Assistente Pessoal**: Lembretes, agendamentos, consultas

## Arquitetura

![Arquitetura da Solução](arquitetura.png)

### Componentes AWS

- **API Gateway**: Recebe webhooks do WhatsApp Business API
- **Lambda Function**: Processa mensagens e integra com serviços de IA
- **DynamoDB**: Armazena histórico de conversas e metadados
- **S3**: Guarda arquivos de mídia (áudio, imagem, documentos)
- **Amazon Bedrock**: IA generativa (Claude 3.5 Sonnet)
- **Amazon Transcribe**: Converte áudio em texto

## Deploy

### Pré-requisitos

- [Terraform](https://terraform.io) >= 1.0
- [AWS CLI](https://aws.amazon.com/cli/) configurado
- Token do WhatsApp Business API

### Configuração

1. **Clone o repositório**
```bash
git clone https://github.com/01001102/whatsapp-ai-assistant-terraform.git
cd whatsapp-ai-assistant-terraform
```

2. **Configure as variáveis**
```bash
cp terraform.tfvars.example terraform.tfvars
# Edite terraform.tfvars com seus tokens
```

3. **Execute o deploy**
```bash
./deploy.sh
```

4. **Configure o webhook no WhatsApp**
Use a URL retornada pelo comando anterior no painel do WhatsApp Business API.

### Variáveis de Configuração

```hcl
aws_region = "us-east-1"
project_name = "whatsapp-ai-assistant"
whatsapp_token = "SEU_TOKEN_WHATSAPP"
whatsapp_verify_token = "SEU_TOKEN_VERIFICACAO"
```

## Custos Estimados

| Ambiente | Uso | Custo Mensal |
|----------|-----|--------------|
| Desenvolvimento | Testes básicos | $5-10 |
| Produção | 1000 msgs/dia | $20-50 |
| Empresarial | Alto volume | Varia conforme uso |

### Detalhamento de Custos

- **Lambda**: ~$0.20 por milhão de requisições
- **DynamoDB**: ~$1.25 por milhão de leituras
- **API Gateway**: ~$3.50 por milhão de chamadas
- **Bedrock**: ~$0.003 por 1K tokens (Claude 3.5)
- **Transcribe**: ~$0.024 por minuto de áudio

## Tecnologias Utilizadas

- **Terraform**: Infraestrutura como código
- **Python**: Linguagem da função Lambda
- **AWS Lambda**: Computação serverless
- **Amazon Bedrock**: IA generativa
- **Amazon DynamoDB**: Banco NoSQL
- **Amazon S3**: Armazenamento de objetos
- **Amazon Transcribe**: Conversão de fala para texto
- **API Gateway**: Gateway de APIs

## Estrutura do Projeto

```
├── main.tf                    # Infraestrutura principal
├── variables.tf               # Variáveis do Terraform
├── outputs.tf                 # Outputs da infraestrutura
├── lambda_function.py         # Código da função Lambda
├── terraform.tfvars.example   # Exemplo de configuração
├── deploy.sh                  # Script de deploy
├── arquitetura.png           # Diagrama da arquitetura
└── README.md                 # Documentação
```

## Limpeza

Para remover todos os recursos criados:

```bash
terraform destroy
```
**Desenvolvido por Ivan de França**