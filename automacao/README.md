# 🤖 Automação de Agendamento — Instagram (Ar-Condicionado)

Sistema automatizado para agendar posts no Instagram via **Meta Graph API**.

---

## 📂 Estrutura de Arquivos

```
automacao/
├── README.md                  ← Este arquivo (guia completo)
├── instagram_scheduler.py     ← Módulo principal (funções de agendamento)
├── gerar_conteudo.py          ← Gera conteúdo semanal (legendas prontas)
├── agendar_semana.py          ← Executa o agendamento da semana
├── config.exemplo.json        ← Template de configuração (copiar → config.json)
├── requirements.txt           ← Dependências Python
└── .gitignore                 ← Protege credenciais
```

---

## 🚀 Setup Rápido (15 minutos)

### Passo 1: Pré-requisitos

Antes de começar, você precisa:

- [x] Python 3.8+ instalado
- [x] Conta **Instagram Business** (ou Creator) — não funciona com conta pessoal
- [x] **Facebook Page** conectada ao Instagram
- [x] App criado no [Meta Developers](https://developers.facebook.com/)

### Passo 2: Criar App no Meta Developers

1. Acesse: https://developers.facebook.com/apps/
2. Clique em **"Criar App"**
3. Selecione **"Business"** como tipo
4. Dê um nome (ex: "Agendador Instagram AC")
5. No painel do app, vá em **"Adicionar Produto"** → **"Instagram Graph API"** → Configurar
6. Em **Permissões**, solicite:
   - `instagram_basic`
   - `instagram_content_publish`
   - `pages_read_engagement`
   - `pages_show_list`

### Passo 3: Gerar Token de Acesso

1. Acesse: https://developers.facebook.com/tools/explorer/
2. Selecione seu App
3. Selecione as permissões acima
4. Clique em **"Gerar Token de Acesso"**
5. Autorize com sua conta Facebook
6. **COPIE o token** (ele é temporário — 1h)

### Passo 4: Converter para Token de Longa Duração (~60 dias)

No terminal:
```bash
curl -i -X GET "https://graph.facebook.com/v21.0/oauth/access_token?grant_type=fb_exchange_token&client_id=SEU_APP_ID&client_secret=SEU_APP_SECRET&fb_exchange_token=SEU_TOKEN_CURTO"
```

O token retornado dura ~60 dias. **Salve-o no config.json**.

### Passo 5: Descobrir seu Page ID

1. Acesse sua Facebook Page
2. Vá em **Configurações** → **Sobre** → O ID aparece no final da URL
3. Ou use: `https://graph.facebook.com/v21.0/me/accounts?access_token=SEU_TOKEN`

### Passo 6: Configurar o Projeto

```bash
# Instalar dependências
pip install -r requirements.txt

# Criar config.json a partir do template
cp config.exemplo.json config.json

# Editar com suas credenciais
nano config.json  # ou notepad config.json no Windows
```

Preencha o `config.json`:
```json
{
  "access_token": "SEU_TOKEN_DE_LONGA_DURACAO",
  "app_id": "123456789",
  "app_secret": "abc123def456",
  "page_id": "987654321"
}
```

### Passo 7: Testar Conexão

```bash
python instagram_scheduler.py
```

Se aparecer `✅ Token válido!` e `✅ Instagram Business Account ID: ...`, está tudo certo!

---

## 📅 Como Usar no Dia a Dia

### Fluxo Semanal (5 minutos por semana!)

```bash
# 1. Gerar conteúdo da semana (escolha 1, 2, 3 ou 4)
python gerar_conteudo.py --semana 1

# 2. Editar conteudo_semanal.json → trocar URLs placeholder pelas reais
#    (URLs dos vídeos e imagens que você criou no Canva/CapCut)

# 3. Preview do que será agendado (sem publicar)
python agendar_semana.py --preview

# 4. Agendar de verdade!
python agendar_semana.py
```

### Onde Hospedar Imagens/Vídeos (URLs Públicas)

A Meta API exige que as mídias estejam em URLs públicas acessíveis. Opções:

| Serviço | Gratuito? | Ideal Para |
|---------|-----------|-----------|
| [Cloudinary](https://cloudinary.com) | Sim (25GB) | Imagens e vídeos |
| [ImgBB](https://imgbb.com) | Sim | Imagens apenas |
| [AWS S3](https://aws.amazon.com/s3/) | Pago | Profissional |
| Google Drive (com link público) | Sim | Emergência (não recomendado) |

**Recomendação:** Cloudinary — plano gratuito com 25GB, suporta imagens e vídeos.

---

## ⚙️ Funcionalidades

### Tipos de Post Suportados

| Tipo | Suporte | Método |
|------|---------|--------|
| Imagem única | ✅ | `criar_container_imagem()` |
| Carrossel (2-10 imagens) | ✅ | `criar_container_carrossel()` |
| Reels (vídeo) | ✅ | `criar_container_reels()` |
| Stories | ❌ | Não suportado pela API |

### Agendamento

- Agenda posts para até **75 dias** no futuro
- Máximo **25 posts** por janela de 24h
- Posts agendados são publicados automaticamente pela Meta
- Não precisa estar online no horário da publicação!

### Renovação de Token

```bash
# Execute a cada ~50 dias (antes de expirar!)
python -c "from instagram_scheduler import *; config=carregar_config(); renovar_token(config)"
```

---

## 📋 Limitações Importantes

| Limitação | Detalhe |
|-----------|---------|
| Stories | API não suporta publicação de Stories |
| Token | Expira em ~60 dias (renovar antes!) |
| Rate limit | Máximo 25 posts/24h |
| Mídia | Deve estar em URL pública (não aceita upload direto) |
| Container | Expira em 24h se não publicado |
| Carrossel | Mínimo 2, máximo 10 imagens |
| Vídeo | Máx 15 minutos, formato MP4 |
| Imagem | JPG/PNG, máx 8MB |

---

## 🔧 Troubleshooting

| Erro | Solução |
|------|---------|
| "Token inválido" | Gere novo token no Graph Explorer e atualize config.json |
| "Nenhuma conta Instagram Business" | Converta conta para Business/Creator e vincule à Page |
| "Container expired" | Containers expiram em 24h. Crie e publique no mesmo dia. |
| "Rate limit reached" | Aguarde 24h. Máximo 25 posts/dia. |
| "Invalid image URL" | A URL precisa ser pública. Teste abrindo no navegador anônimo. |
| "Video processing failed" | Vídeo corrompido ou formato inválido. Use MP4, H.264, AAC. |

---

## 📊 Resumo do Fluxo

```
┌─────────────────────────────────────────────────────┐
│                 FLUXO SEMANAL                       │
├─────────────────────────────────────────────────────┤
│                                                     │
│  DOMINGO:                                           │
│  1. Gravar vídeos da semana (Reels + Antes/Depois) │
│  2. Criar carrosséis no Canva                       │
│  3. Upload para Cloudinary (obter URLs)             │
│                                                     │
│  SEGUNDA DE MANHÃ:                                  │
│  4. python gerar_conteudo.py --semana X             │
│  5. Editar conteudo_semanal.json (colar URLs)       │
│  6. python agendar_semana.py --preview              │
│  7. python agendar_semana.py                        │
│                                                     │
│  PRONTO! Posts serão publicados automaticamente!    │
│                                                     │
│  DURANTE A SEMANA:                                  │
│  - Responder comentários e directs (manual)         │
│  - Postar stories de bastidores (manual, no celular)│
│                                                     │
└─────────────────────────────────────────────────────┘
```

---

## 🔐 Segurança

- **NUNCA** suba `config.json` para o GitHub (já está no .gitignore)
- **NUNCA** compartilhe seu token de acesso
- Renove o token a cada 50 dias
- Use variáveis de ambiente em produção

---

## 📞 Suporte

Se tiver problemas:
1. Verifique se o token está válido: `python instagram_scheduler.py`
2. Confira permissões do app no Meta Developers
3. Teste URLs das mídias abrindo no navegador anônimo
4. Verifique se a conta Instagram é Business (não pessoal)
