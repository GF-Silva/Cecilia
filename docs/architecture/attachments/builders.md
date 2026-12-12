# Builders

## DatabaseToOpenRouterMessageBuilder

### Ações ao transformar as mensagens no builder

- Gerar o link temporário pré assinado para imagens
- Gerar o Base64 para arquivos de áudio
- Formatar os attachments com a estrutura da openrouter

## OpenRouterReasoningBuilder

- Retorna uma instancia de `Reasoning` do `OpenRouter`
- Recebe os params:
  - type: 'text' | 'encrypted_data' | 'summary'
  - format: str
  - reasoning_id: str | None = None
  - index: int | None = None
  - text: str | None = None
  - signature: str | None = None
  - encrypted_data: str | None = None

## OpenRouterAttachmentBuilder

- Retorna uma instancia de `Content` do `OpenRouter`, sendo `TextContent` | `AudioContent` | `ImageContent`
- Chama a `R2Integration` para construir o arquivo do item (presigned URL | bytes)
- Recebe os params:
  - mime_type: str
  - file_path: str
