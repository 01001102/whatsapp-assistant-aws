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