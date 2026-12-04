# Facades

## AttachmentShowFacade (Feito)

- Chamar o `ChatService` para pegar os dados de um chat
- Chamar o `ChatAccessPolicy` para verificar se o user pode acessar o chat
- Chamar o `MessageService` para pegar os dados de uma mensagem
- Chamar o `MessageAccessPolicy` para verificar se o user pode acessar a mensagem
- Chamar o `AttachmentService` para pegar os dados de um attachment
- Chamar o `AttachmentAccessPolicy` para verificar se o user pode acessar o attachment

## AttachmentCreateFacade (Fazendo)

- Chamar o `ChatService` para pegar os dados de um chat
- Chamar o `ChatAccessPolicy` para verificar se o user pode acessar o chat
- Chamar o `MessageService` para pegar os dados de uma mensagem
- Chamar o `MessageAccessPolicy` para verificar se o user pode acessar a mensagem
- Chamar o `AttachmentAccessPolicy` para verificar se o user pode criar um attachment

## AttachmentModifyFacade (Feito)

- Chamar o `ChatService` para pegar os dados de um chat
- Chamar o `ChatAccessPolicy` para verificar se o user pode acessar o chat
- Chamar o `MessageService` para pegar os dados de uma mensagem
- Chamar o `MessageAccessPolicy` para verificar se o user pode acessar a mensagem
- Chamar o `AttachmentService` para pegar os dados de um attachment
- Chamar o `AttachmentAccessPolicy` para verificar se o user pode modificar o attachment
