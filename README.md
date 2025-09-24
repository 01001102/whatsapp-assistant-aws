# Assistente de IA Generativa para WhatsApp com AWS

## Para que serve esta solução?

Esta solução permite criar um **assistente virtual inteligente** que funciona diretamente no WhatsApp, capaz de:

### Conversas Naturais
- Responder perguntas em português brasileiro
- Manter contexto da conversa
- Entender linguagem natural e gírias

### Processamento de Áudio
- Transcrever notas de voz automaticamente
- Responder ao conteúdo transcrito
- Suporte a múltiplos idiomas

### Análise de Imagens
- Descrever fotos enviadas
- Identificar objetos, pessoas, textos
- Responder perguntas sobre imagens

### Processamento de Documentos
- Extrair informações de PDFs
- Resumir documentos
- Responder perguntas sobre o conteúdo

## Casos de Uso Práticos

- **Atendimento ao Cliente**: Resposta automática 24/7
- **Suporte Técnico**: Diagnóstico inicial de problemas
- **Educação**: Tutor virtual para estudantes
- **Vendas**: Qualificação de leads e informações de produtos
- **Assistente Pessoal**: Lembretes, agendamentos, consultas

## Arquitetura

```mermaid
graph LR
    A[Usuário WhatsApp] --> B[WhatsApp Business API]
    B --> C[API Gateway]
    C --> D[Lambda Function]
    D --> E[DynamoDB]
    D --> F[S3 Bucket]
    D --> G[Amazon Bedrock]
    D --> H[Amazon Transcribe]
    
    subgraph "AWS Cloud"
        C
        D
        E
        F
        G
        H
    end
    
    style A fill:#e1d5e7
    style B fill:#fff2cc
    style C fill:#dae8fc
    style D fill:#d5e8d4
    style E fill:#f8cecc
    style F fill:#f8cecc
    style G fill:#ffe6cc
    style H fill:#ffe6cc
```

A solução utiliza uma arquitetura serverless na AWS:
- **API Gateway**: Recebe webhooks do WhatsApp
- **Lambda**: Processa mensagens e integra com IA
- **DynamoDB**: Armazena histórico de conversas
- **S3**: Guarda arquivos de mídia
- **Bedrock**: IA generativa (Claude 3.5)
- **Transcribe**: Converte áudio em texto

## Deploy Rápido

```bash
# 1. Configure suas credenciais
cp terraform.tfvars.example terraform.tfvars
# Edite com seu token WhatsApp

# 2. Deploy automático
./deploy.sh

# 3. Configure webhook no WhatsApp
# Use a URL que aparecerá no final do deploy
```

## Pré-requisitos

- [Terraform](https://terraform.io) instalado
- [AWS CLI](https://aws.amazon.com/cli/) configurado
- Token WhatsApp Business API

## Custos Estimados
- **Desenvolvimento/Teste**: ~$5-10/mês
- **Produção (1000 msgs/dia)**: ~$20-50/mês
- **Escala empresarial**: Varia conforme uso

## Limpeza

```bash
terraform destroy
```

---

**Obrigado!**

**Atenciosamente,**

[Eli](https://www.linkedin.com/in/lizfue/)

---

## Segurança

Veja [CONTRIBUTING](CONTRIBUTING.md#security-issue-notifications) para mais informações.

## Licença

Esta biblioteca está licenciada sob a Licença MIT-0. Veja o arquivo LICENSE.