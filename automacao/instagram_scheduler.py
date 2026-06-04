#!/usr/bin/env python3
"""
Instagram Post Scheduler — Agendamento Automático via Meta Graph API
====================================================================
Agenda posts (imagens, carrosséis e reels) no Instagram automaticamente
usando a Meta Graph API (Content Publishing API).

Requisitos:
- Conta Business/Creator no Instagram
- Facebook Page conectada ao Instagram
- App criado no Meta Developers com permissões:
  instagram_basic, instagram_content_publish, pages_read_engagement

Autor: Automação para Manutenção de Ar-Condicionado
"""

import os
import json
import time
import requests
from datetime import datetime, timedelta
from pathlib import Path

# Carregar configuração
CONFIG_PATH = Path(__file__).parent / "config.json"


def carregar_config():
    """Carrega configurações do arquivo config.json"""
    if not CONFIG_PATH.exists():
        print("❌ Arquivo config.json não encontrado!")
        print("   Copie config.exemplo.json para config.json e preencha suas credenciais.")
        exit(1)

    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def verificar_token(config):
    """Verifica se o token de acesso é válido"""
    url = "https://graph.facebook.com/v21.0/me"
    params = {"access_token": config["access_token"]}

    response = requests.get(url, params=params)
    data = response.json()

    if "error" in data:
        print(f"❌ Token inválido: {data['error']['message']}")
        print("   Gere um novo token em: https://developers.facebook.com/tools/explorer/")
        return False

    print(f"✅ Token válido! Conectado como: {data.get('name', 'N/A')}")
    return True


def obter_ig_user_id(config):
    """Obtém o Instagram Business Account ID a partir da Facebook Page"""
    url = f"https://graph.facebook.com/v21.0/{config['page_id']}"
    params = {
        "fields": "instagram_business_account",
        "access_token": config["access_token"]
    }

    response = requests.get(url, params=params)
    data = response.json()

    if "error" in data:
        print(f"❌ Erro ao obter IG User ID: {data['error']['message']}")
        return None

    ig_account = data.get("instagram_business_account", {})
    ig_user_id = ig_account.get("id")

    if not ig_user_id:
        print("❌ Nenhuma conta Instagram Business encontrada vinculada a esta página.")
        return None

    print(f"✅ Instagram Business Account ID: {ig_user_id}")
    return ig_user_id


# =============================================================================
# PUBLICAÇÃO DE IMAGEM ÚNICA
# =============================================================================

def criar_container_imagem(ig_user_id, image_url, caption, config, scheduled_time=None):
    """
    Cria um container de mídia para imagem única.

    Args:
        ig_user_id: ID da conta Instagram Business
        image_url: URL pública da imagem (deve ser acessível pela Meta)
        caption: Legenda do post
        config: Dicionário de configuração
        scheduled_time: Unix timestamp para agendamento (opcional)

    Returns:
        container_id ou None
    """
    url = f"https://graph.facebook.com/v21.0/{ig_user_id}/media"
    payload = {
        "image_url": image_url,
        "caption": caption,
        "access_token": config["access_token"]
    }

    # Se tem horário agendado, usar publicação agendada
    if scheduled_time:
        payload["published"] = False
        payload["scheduled_publish_time"] = int(scheduled_time)

    response = requests.post(url, data=payload)
    data = response.json()

    if "error" in data:
        print(f"❌ Erro ao criar container: {data['error']['message']}")
        return None

    container_id = data.get("id")
    print(f"✅ Container criado: {container_id}")
    return container_id


# =============================================================================
# PUBLICAÇÃO DE CARROSSEL
# =============================================================================

def criar_container_carrossel_item(ig_user_id, image_url, config):
    """Cria um container individual para item do carrossel (sem legenda)"""
    url = f"https://graph.facebook.com/v21.0/{ig_user_id}/media"
    payload = {
        "image_url": image_url,
        "is_carousel_item": True,
        "access_token": config["access_token"]
    }

    response = requests.post(url, data=payload)
    data = response.json()

    if "error" in data:
        print(f"❌ Erro ao criar item do carrossel: {data['error']['message']}")
        return None

    return data.get("id")


def criar_container_carrossel(ig_user_id, image_urls, caption, config, scheduled_time=None):
    """
    Cria um container de carrossel (2-10 imagens).

    Args:
        ig_user_id: ID da conta Instagram Business
        image_urls: Lista de URLs de imagens (2-10)
        caption: Legenda do post
        config: Dicionário de configuração
        scheduled_time: Unix timestamp para agendamento (opcional)

    Returns:
        container_id ou None
    """
    if len(image_urls) < 2 or len(image_urls) > 10:
        print("❌ Carrossel precisa ter entre 2 e 10 imagens!")
        return None

    # Criar containers individuais para cada imagem
    children_ids = []
    for i, img_url in enumerate(image_urls):
        print(f"   Criando slide {i + 1}/{len(image_urls)}...")
        child_id = criar_container_carrossel_item(ig_user_id, img_url, config)
        if child_id:
            children_ids.append(child_id)
        else:
            print(f"❌ Falha no slide {i + 1}. Abortando carrossel.")
            return None
        time.sleep(1)  # Respeitar rate limit

    # Criar container principal do carrossel
    url = f"https://graph.facebook.com/v21.0/{ig_user_id}/media"
    payload = {
        "media_type": "CAROUSEL",
        "children": ",".join(children_ids),
        "caption": caption,
        "access_token": config["access_token"]
    }

    if scheduled_time:
        payload["published"] = False
        payload["scheduled_publish_time"] = int(scheduled_time)

    response = requests.post(url, data=payload)
    data = response.json()

    if "error" in data:
        print(f"❌ Erro ao criar carrossel: {data['error']['message']}")
        return None

    container_id = data.get("id")
    print(f"✅ Carrossel criado: {container_id} ({len(children_ids)} slides)")
    return container_id


# =============================================================================
# PUBLICAÇÃO DE REELS (VÍDEO)
# =============================================================================

def criar_container_reels(ig_user_id, video_url, caption, config,
                          cover_url=None, share_to_feed=True, scheduled_time=None):
    """
    Cria um container de Reels (vídeo).

    Args:
        ig_user_id: ID da conta Instagram Business
        video_url: URL pública do vídeo (MP4, máx 15min)
        caption: Legenda do post
        config: Dicionário de configuração
        cover_url: URL da imagem de capa (opcional)
        share_to_feed: Compartilhar no feed também (padrão: True)
        scheduled_time: Unix timestamp para agendamento (opcional)

    Returns:
        container_id ou None
    """
    url = f"https://graph.facebook.com/v21.0/{ig_user_id}/media"
    payload = {
        "media_type": "REELS",
        "video_url": video_url,
        "caption": caption,
        "share_to_feed": share_to_feed,
        "access_token": config["access_token"]
    }

    if cover_url:
        payload["cover_url"] = cover_url

    if scheduled_time:
        payload["published"] = False
        payload["scheduled_publish_time"] = int(scheduled_time)

    response = requests.post(url, data=payload)
    data = response.json()

    if "error" in data:
        print(f"❌ Erro ao criar Reels: {data['error']['message']}")
        return None

    container_id = data.get("id")
    print(f"✅ Reels container criado: {container_id}")
    return container_id


# =============================================================================
# VERIFICAR STATUS E PUBLICAR
# =============================================================================

def verificar_status_container(container_id, config):
    """
    Verifica o status de processamento do container.
    Necessário antes de publicar (especialmente para vídeos).

    Returns: "FINISHED", "IN_PROGRESS", "ERROR" ou None
    """
    url = f"https://graph.facebook.com/v21.0/{container_id}"
    params = {
        "fields": "status_code,status",
        "access_token": config["access_token"]
    }

    response = requests.get(url, params=params)
    data = response.json()

    if "error" in data:
        print(f"❌ Erro ao verificar status: {data['error']['message']}")
        return None

    status = data.get("status_code", "UNKNOWN")
    return status


def aguardar_processamento(container_id, config, max_tentativas=30, intervalo=10):
    """
    Aguarda o container ser processado (útil para vídeos).
    Verifica o status a cada X segundos até "FINISHED" ou erro.
    """
    print(f"⏳ Aguardando processamento do container {container_id}...")

    for tentativa in range(max_tentativas):
        status = verificar_status_container(container_id, config)

        if status == "FINISHED":
            print(f"✅ Container processado com sucesso!")
            return True
        elif status == "ERROR":
            print(f"❌ Erro no processamento do container!")
            return False
        elif status == "IN_PROGRESS":
            print(f"   ⏳ Processando... (tentativa {tentativa + 1}/{max_tentativas})")
            time.sleep(intervalo)
        else:
            print(f"   Status: {status} (tentativa {tentativa + 1}/{max_tentativas})")
            time.sleep(intervalo)

    print("❌ Timeout! Container não foi processado a tempo.")
    return False


def publicar_container(ig_user_id, container_id, config):
    """
    Publica um container já processado.
    Use SOMENTE para posts sem agendamento (publicação imediata).
    Posts agendados são publicados automaticamente pela Meta.

    Returns:
        post_id ou None
    """
    url = f"https://graph.facebook.com/v21.0/{ig_user_id}/media_publish"
    payload = {
        "creation_id": container_id,
        "access_token": config["access_token"]
    }

    response = requests.post(url, data=payload)
    data = response.json()

    if "error" in data:
        print(f"❌ Erro ao publicar: {data['error']['message']}")
        return None

    post_id = data.get("id")
    print(f"✅ Post publicado com sucesso! ID: {post_id}")
    return post_id


# =============================================================================
# AGENDAMENTO SEMANAL
# =============================================================================

def calcular_horario_agendamento(dia_semana, hora, minuto, semana_offset=0):
    """
    Calcula o Unix timestamp para o próximo dia/hora desejado.

    Args:
        dia_semana: 0=Segunda, 1=Terça, ..., 6=Domingo
        hora: Hora (0-23)
        minuto: Minuto (0-59)
        semana_offset: Quantas semanas no futuro (0=esta semana, 1=próxima, etc)

    Returns:
        Unix timestamp
    """
    agora = datetime.now()
    dias_ate_alvo = (dia_semana - agora.weekday()) % 7
    if dias_ate_alvo == 0 and (agora.hour > hora or (agora.hour == hora and agora.minute >= minuto)):
        dias_ate_alvo = 7  # Já passou hoje, pular pra próxima semana

    data_alvo = agora + timedelta(days=dias_ate_alvo + (semana_offset * 7))
    data_alvo = data_alvo.replace(hour=hora, minute=minuto, second=0, microsecond=0)

    return int(data_alvo.timestamp())


def agendar_semana_completa(ig_user_id, config, conteudo_semanal):
    """
    Agenda uma semana completa de posts.

    Args:
        ig_user_id: ID da conta IG Business
        config: Configurações
        conteudo_semanal: Lista de dicts com o conteúdo de cada dia

    Formato de conteudo_semanal:
    [
        {
            "dia_semana": 0,  # 0=Seg, 1=Ter, ..., 6=Dom
            "hora": 11,
            "minuto": 30,
            "tipo": "imagem" | "carrossel" | "reels",
            "caption": "Legenda do post...",
            "image_url": "https://...",           # para imagem única
            "image_urls": ["url1", "url2", ...],  # para carrossel
            "video_url": "https://...",           # para reels
            "cover_url": "https://...",           # capa do reels (opcional)
            "descricao": "Segunda - Reels Dica Rápida"  # identificação
        },
        ...
    ]
    """
    print("\n" + "=" * 60)
    print("📅 AGENDAMENTO SEMANAL — Instagram")
    print("=" * 60)

    resultados = []

    for i, post in enumerate(conteudo_semanal):
        dia_nome = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]
        desc = post.get("descricao", f"Post {i + 1}")

        print(f"\n{'─' * 40}")
        print(f"📌 [{dia_nome[post['dia_semana']]}] {desc}")
        print(f"   Horário: {post['hora']:02d}:{post['minuto']:02d}")

        # Calcular timestamp de agendamento
        scheduled_time = calcular_horario_agendamento(
            post["dia_semana"], post["hora"], post["minuto"]
        )
        data_formatada = datetime.fromtimestamp(scheduled_time).strftime("%d/%m/%Y %H:%M")
        print(f"   Agendado para: {data_formatada}")

        # Criar container de acordo com o tipo
        container_id = None
        tipo = post.get("tipo", "imagem")

        if tipo == "imagem":
            container_id = criar_container_imagem(
                ig_user_id, post["image_url"], post["caption"], config, scheduled_time
            )
        elif tipo == "carrossel":
            container_id = criar_container_carrossel(
                ig_user_id, post["image_urls"], post["caption"], config, scheduled_time
            )
        elif tipo == "reels":
            container_id = criar_container_reels(
                ig_user_id, post["video_url"], post["caption"], config,
                cover_url=post.get("cover_url"), scheduled_time=scheduled_time
            )

        resultado = {
            "descricao": desc,
            "dia": dia_nome[post["dia_semana"]],
            "horario": f"{post['hora']:02d}:{post['minuto']:02d}",
            "agendado_para": data_formatada,
            "container_id": container_id,
            "status": "✅ Agendado" if container_id else "❌ Falhou"
        }
        resultados.append(resultado)

        # Respeitar rate limit
        time.sleep(2)

    # Resumo final
    print("\n" + "=" * 60)
    print("📊 RESUMO DO AGENDAMENTO")
    print("=" * 60)

    sucesso = sum(1 for r in resultados if r["container_id"])
    falha = len(resultados) - sucesso

    for r in resultados:
        print(f"   {r['status']} | {r['dia']} {r['horario']} | {r['descricao']}")

    print(f"\n   Total: {sucesso} agendados ✅ | {falha} falharam ❌")
    print("=" * 60)

    return resultados


# =============================================================================
# FUNÇÕES UTILITÁRIAS
# =============================================================================

def renovar_token(config):
    """
    Renova o token de acesso de longa duração.
    Tokens de longa duração expiram em ~60 dias.
    Execute esta função antes que expire!
    """
    url = "https://graph.facebook.com/v21.0/oauth/access_token"
    params = {
        "grant_type": "fb_exchange_token",
        "client_id": config["app_id"],
        "client_secret": config["app_secret"],
        "fb_exchange_token": config["access_token"]
    }

    response = requests.get(url, params=params)
    data = response.json()

    if "error" in data:
        print(f"❌ Erro ao renovar token: {data['error']['message']}")
        return None

    novo_token = data.get("access_token")
    expires_in = data.get("expires_in", 0)
    dias_validade = expires_in // 86400

    print(f"✅ Token renovado! Válido por mais {dias_validade} dias.")

    # Salvar novo token no config
    config["access_token"] = novo_token
    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, ensure_ascii=False)

    print(f"✅ Token salvo em {CONFIG_PATH}")
    return novo_token


def listar_posts_agendados(ig_user_id, config):
    """Lista todos os posts agendados (ainda não publicados)"""
    url = f"https://graph.facebook.com/v21.0/{ig_user_id}/media"
    params = {
        "fields": "id,caption,media_type,timestamp,status",
        "access_token": config["access_token"]
    }

    response = requests.get(url, params=params)
    data = response.json()

    if "error" in data:
        print(f"❌ Erro: {data['error']['message']}")
        return []

    posts = data.get("data", [])
    print(f"\n📋 Posts encontrados: {len(posts)}")
    for post in posts:
        print(f"   ID: {post['id']} | Tipo: {post.get('media_type', 'N/A')} | "
              f"Status: {post.get('status', 'N/A')}")

    return posts


# =============================================================================
# EXECUÇÃO PRINCIPAL
# =============================================================================

if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("📱 INSTAGRAM SCHEDULER — Manutenção de Ar-Condicionado")
    print("=" * 60)

    # Carregar configuração
    config = carregar_config()

    # Verificar token
    if not verificar_token(config):
        exit(1)

    # Obter Instagram User ID
    ig_user_id = obter_ig_user_id(config)
    if not ig_user_id:
        exit(1)

    print("\n✅ Sistema pronto para agendamento!")
    print("\nUso:")
    print("  1. Preencha o arquivo 'conteudo_semanal.json' com seus posts")
    print("  2. Execute: python agendar_semana.py")
    print("  3. Ou use as funções diretamente no seu código")
    print("\nExemplo de publicação imediata:")
    print("  container = criar_container_imagem(ig_user_id, url, legenda, config)")
    print("  publicar_container(ig_user_id, container, config)")
    print("\nExemplo de agendamento:")
    print("  timestamp = calcular_horario_agendamento(0, 11, 30)  # Seg 11:30")
    print("  criar_container_imagem(ig_user_id, url, legenda, config, timestamp)")
