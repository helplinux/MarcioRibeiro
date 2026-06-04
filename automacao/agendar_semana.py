#!/usr/bin/env python3
"""
Agendar Semana Completa — Script de Execução
==============================================
Lê o arquivo conteudo_semanal.json e agenda todos os posts
da semana automaticamente via Meta Graph API.

Uso:
    python agendar_semana.py
    python agendar_semana.py --semana 1
    python agendar_semana.py --preview  (mostra o que será agendado sem executar)
"""

import json
import sys
from pathlib import Path
from datetime import datetime

from instagram_scheduler import (
    carregar_config,
    verificar_token,
    obter_ig_user_id,
    agendar_semana_completa,
    calcular_horario_agendamento
)

CONTEUDO_PATH = Path(__file__).parent / "conteudo_semanal.json"


def carregar_conteudo_semanal():
    """Carrega o conteúdo semanal do arquivo JSON"""
    if not CONTEUDO_PATH.exists():
        print("❌ Arquivo conteudo_semanal.json não encontrado!")
        print("   Execute primeiro: python gerar_conteudo.py")
        exit(1)

    with open(CONTEUDO_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def preview_agendamento(conteudo):
    """Mostra um preview do que será agendado (sem executar)"""
    dia_nome = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]

    print("\n" + "=" * 60)
    print("👁️  PREVIEW DO AGENDAMENTO (sem publicar)")
    print("=" * 60)

    for i, post in enumerate(conteudo):
        timestamp = calcular_horario_agendamento(
            post["dia_semana"], post["hora"], post["minuto"]
        )
        data_formatada = datetime.fromtimestamp(timestamp).strftime("%d/%m/%Y %H:%M")

        print(f"\n{'─' * 40}")
        print(f"📌 Post {i + 1}: {post.get('descricao', 'Sem descrição')}")
        print(f"   📅 {dia_nome[post['dia_semana']]} — {data_formatada}")
        print(f"   🎬 Tipo: {post.get('tipo', 'imagem').upper()}")
        print(f"   📝 Legenda: {post.get('caption', '')[:80]}...")

        if post.get("tipo") == "carrossel":
            n_slides = len(post.get("image_urls", []))
            print(f"   🖼️  Slides: {n_slides}")
        elif post.get("tipo") == "reels":
            print(f"   🎥 Vídeo: {post.get('video_url', 'N/A')[:60]}...")

    print(f"\n{'=' * 60}")
    print(f"📊 Total: {len(conteudo)} posts para agendar")
    print(f"{'=' * 60}")


def main():
    # Verificar argumentos
    modo_preview = "--preview" in sys.argv

    print("\n" + "=" * 60)
    print("📅 AGENDADOR SEMANAL — Instagram Ar-Condicionado")
    print("=" * 60)

    # Carregar conteúdo
    conteudo = carregar_conteudo_semanal()
    print(f"\n📄 Conteúdo carregado: {len(conteudo)} posts para agendar")

    # Se é preview, mostrar e sair
    if modo_preview:
        preview_agendamento(conteudo)
        print("\n💡 Para agendar de verdade, execute sem --preview:")
        print("   python agendar_semana.py")
        return

    # Confirmar execução
    print("\n⚠️  ATENÇÃO: Isso vai AGENDAR posts reais no seu Instagram!")
    confirmacao = input("   Deseja continuar? (s/n): ").strip().lower()

    if confirmacao != "s":
        print("   Cancelado pelo usuário.")
        return

    # Carregar config e verificar
    config = carregar_config()

    if not verificar_token(config):
        exit(1)

    ig_user_id = obter_ig_user_id(config)
    if not ig_user_id:
        exit(1)

    # Agendar!
    resultados = agendar_semana_completa(ig_user_id, config, conteudo)

    # Salvar log
    log_path = Path(__file__).parent / "logs"
    log_path.mkdir(exist_ok=True)

    log_file = log_path / f"agendamento_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(log_file, "w", encoding="utf-8") as f:
        json.dump(resultados, f, indent=2, ensure_ascii=False)

    print(f"\n📄 Log salvo em: {log_file}")


if __name__ == "__main__":
    main()
