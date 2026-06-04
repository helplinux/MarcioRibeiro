#!/usr/bin/env python3
"""
Gerador de Conteúdo Semanal — conteudo_semanal.json
=====================================================
Gera o arquivo JSON com todo o conteúdo da semana baseado
nos templates do plano de marketing.

Uso:
    python gerar_conteudo.py --semana 1
    python gerar_conteudo.py --semana 2
    python gerar_conteudo.py --semana 3
    python gerar_conteudo.py --semana 4

O arquivo gerado (conteudo_semanal.json) é lido pelo agendar_semana.py
"""

import json
import sys
from pathlib import Path

OUTPUT_PATH = Path(__file__).parent / "conteudo_semanal.json"


# =============================================================================
# CONTEÚDO DAS 4 SEMANAS (Legendas prontas)
# =============================================================================

SEMANA_01 = [
    {
        "dia_semana": 0,  # Segunda
        "hora": 11,
        "minuto": 30,
        "tipo": "reels",
        "descricao": "Reels - Dica Rápida: Vazamento de Água",
        "video_url": "URL_DO_VIDEO_REELS_AQUI",
        "cover_url": "",
        "caption": """💧 Vaza água no seu ar-condicionado?

Essa é a reclamação nº 1 que recebo. E a causa quase sempre é a mesma: dreno entupido por sujeira acumulada.

O que acontece:
→ Sujeira se acumula no dreno ao longo dos meses
→ A água não escoa e transborda pela bandeja
→ Resultado: forro manchado, mofo e até curto-circuito

A solução? Manutenção preventiva semestral. Resolve ANTES de virar problema.

📌 Salva esse vídeo e manda pro colega que vive reclamando do ar!

📲 Quer agendar sua manutenção? Link na bio!

#arcondicionado #manutencaopreventiva #climatizacao #vazamento #drenagem #dicadodia #refrigeracao #split #manutencao #arcondicionadosplit #economiaenergia #qualidadedoar #limpezadear"""
    },
    {
        "dia_semana": 1,  # Terça
        "hora": 18,
        "minuto": 0,
        "tipo": "carrossel",
        "descricao": "Carrossel - Qualidade do Ar",
        "image_urls": [
            "URL_SLIDE_1_CAPA",
            "URL_SLIDE_2_PROBLEMA",
            "URL_SLIDE_3_ACUMULA",
            "URL_SLIDE_4_FILTRO",
            "URL_SLIDE_5_RISCOS",
            "URL_SLIDE_6_SOLUCAO",
            "URL_SLIDE_7_CTA"
        ],
        "caption": """🫁 Você sabe o que está respirando agora?

Se o ar-condicionado do seu escritório não recebe manutenção há mais de 6 meses, a resposta pode te assustar.

O ar interno pode ser até 5x mais poluído que o externo (dados da OMS). E tudo isso circula no ambiente fechado:

🦠 Fungos e bactérias
🕷️ Ácaros
🌫️ Poeira acumulada
🤢 Mofo

O resultado? Rinite, sinusite, dores de cabeça e queda de produtividade da equipe.

A boa notícia: nosso Plano de Manutenção Preventiva resolve isso de forma simples e acessível. ✅

Desliza pra ver todos os detalhes ➡️

📲 Quer proteger sua equipe? Link na bio → orçamento sem compromisso!

💬 Ou mande "EU QUERO" no direct!

#qualidadedoar #saudenotrabalho #arcondicionado #manutencaopreventiva #PMOC #alergia #rinite #climatizacao #escritorio #bemestar #produtividade #refrigeracao #limpezadear #ambientesaudavel"""
    },
    {
        "dia_semana": 3,  # Quinta
        "hora": 12,
        "minuto": 0,
        "tipo": "reels",
        "descricao": "Vídeo Antes e Depois - Serpentina",
        "video_url": "URL_DO_VIDEO_ANTES_DEPOIS_AQUI",
        "cover_url": "",
        "caption": """😱 Olha o estado dessa serpentina...

Esse ar-condicionado "funcionava normalmente" segundo o cliente. Mas olha o que encontramos:

❌ Serpentina coberta de sujeira
❌ Bandeja com acúmulo de limo
❌ Ar contaminado circulando no escritório inteiro

E o pior: a equipe respirava isso TODOS OS DIAS. 8 horas por dia. 5 dias por semana.

✅ Depois da nossa manutenção preventiva:
• Serpentina como nova
• Ar puro e saudável
• Consumo de energia reduzido
• Zero risco de parada por entupimento

O ar da sua empresa está assim? Só tem um jeito de descobrir. 👇

📲 Agende uma avaliação GRATUITA — link na bio!
💬 Ou mande "EU QUERO" no direct!

#antesedepois #manutencaopreventiva #arcondicionado #serpentina #limpeza #climatizacao #refrigeracao #escritorio #qualidadedoar #saudenotrabalho #PMOC #economiaenergia #contadeluz #split"""
    },
    {
        "dia_semana": 4,  # Sexta
        "hora": 17,
        "minuto": 0,
        "tipo": "reels",
        "descricao": "Reels - Depoimento de Cliente",
        "video_url": "URL_DO_VIDEO_DEPOIMENTO_AQUI",
        "cover_url": "",
        "caption": """⭐ Quando o cliente manda isso, a gente sabe que está no caminho certo!

Nosso compromisso é simples:
✅ Ar-condicionado funcionando perfeitamente
✅ Sem surpresas e sem emergências
✅ Economia real na conta de luz
✅ Equipe respirando ar limpo

E o melhor: tudo isso com um plano de manutenção preventiva que cabe no seu orçamento.

Quer ter essa tranquilidade também?

📲 Link na bio → Orçamento gratuito pelo WhatsApp!
💬 Ou mande "EU QUERO" no direct!

#depoimento #clientesatisfeito #manutencaopreventiva #arcondicionado #confianca #qualidade #climatizacao #refrigeracao #avaliacaocliente #recomendacao #feedback"""
    }
]

SEMANA_02 = [
    {
        "dia_semana": 0,  # Segunda
        "hora": 11,
        "minuto": 30,
        "tipo": "reels",
        "descricao": "Reels - Dica Rápida: Barulho Estranho",
        "video_url": "URL_DO_VIDEO_REELS_AQUI",
        "cover_url": "",
        "caption": """🔊 Seu ar-condicionado tá fazendo barulho estranho?

Antes de entrar em pânico, saiba que as 3 causas mais comuns são:

1️⃣ Filtro sujo vibrando — sujeira acumulada faz a turbina forçar
2️⃣ Hélice do ventilador desalinhada — pode travar o motor
3️⃣ Peça interna solta — parafuso, suporte ou aleta quebrada

A boa notícia? Tudo isso se identifica e resolve na manutenção preventiva. ✅

Nada de esperar quebrar pra consertar. Prevenção = economia + tranquilidade.

💬 Comenta "BARULHO" que eu te mando um checklist gratuito de diagnóstico!

📲 Ou chama no direct pra agendar sua avaliação.

#arcondicionado #barulho #manutencaopreventiva #climatizacao #refrigeracao #split #dicadodia #manutencao #problemasdear #dica #conserto"""
    },
    {
        "dia_semana": 1,  # Terça
        "hora": 18,
        "minuto": 0,
        "tipo": "carrossel",
        "descricao": "Carrossel - 5 Sinais de Problema",
        "image_urls": [
            "URL_SLIDE_1_CAPA",
            "URL_SLIDE_2_SINAL1",
            "URL_SLIDE_3_SINAL2",
            "URL_SLIDE_4_SINAL3",
            "URL_SLIDE_5_SINAL4",
            "URL_SLIDE_6_SINAL5",
            "URL_SLIDE_7_SOLUCAO",
            "URL_SLIDE_8_CTA"
        ],
        "caption": """🚨 5 sinais de que seu ar-condicionado está pedindo socorro:

1️⃣ Demora pra resfriar o ambiente
2️⃣ Cheiro desagradável ao ligar
3️⃣ Vazamento de água
4️⃣ Barulhos incomuns
5️⃣ Conta de luz cada vez mais alta

Se você identificou 2 ou mais... ⚠️ É hora de agir!

A boa notícia: TUDO se resolve com manutenção preventiva. ✅

E o melhor: custa MUITO menos que um conserto emergencial.

Desliza pra ver os detalhes e a solução ➡️

📲 Link na bio → Orçamento gratuito pelo WhatsApp!
💬 Mande "EU QUERO" no direct!

📌 Salva esse post e manda pro gestor do seu prédio/escritório!

#arcondicionado #manutencaopreventiva #sinaisdeproblema #climatizacao #refrigeracao #split #economia #contadeluz #saudenotrabalho #qualidadedoar #PMOC #manutencao #dica #escritorio"""
    },
    {
        "dia_semana": 3,  # Quinta
        "hora": 12,
        "minuto": 0,
        "tipo": "reels",
        "descricao": "Vídeo Antes e Depois - Filtro Escritório",
        "video_url": "URL_DO_VIDEO_ANTES_DEPOIS_AQUI",
        "cover_url": "",
        "caption": """🤢 Isso aqui é o filtro de ar-condicionado de um escritório.

15 pessoas. 4 meses sem manutenção. Resultado? Esse tapete de sujeira.

Sabe aquele cheiro ruim quando liga o ar? É ISSO que você está respirando:
🦠 Fungos
🕷️ Ácaros
🌫️ Poeira compactada
🤧 Alérgenos

✅ Depois da nossa manutenção:
• Filtro como novo
• Ar puro e sem odor
• Equipe mais saudável

Não deixe a saúde da sua equipe em risco.

📲 "EU QUERO" no direct = orçamento sem compromisso!
🔗 Ou clique no link da bio!

#filtrodear #qualidadedoar #saude #alergia #manutencao #arcondicionado #antesedepois #escritorio #saudenotrabalho #limpeza #climatizacao #bemestar #produtividade"""
    },
    {
        "dia_semana": 4,  # Sexta
        "hora": 17,
        "minuto": 0,
        "tipo": "reels",
        "descricao": "Reels - FAQ: Frequência de Manutenção",
        "video_url": "URL_DO_VIDEO_FAQ_AQUI",
        "cover_url": "",
        "caption": """❓ "De quanto em quanto tempo devo fazer manutenção?"

Essa é uma das perguntas que MAIS recebo! Resposta rápida:

🏠 Residencial → A cada 6 meses
   (Com pets ou alérgicos: 4 meses)

🏢 Comercial (escritórios, lojas) → A cada 3–4 meses

🏥 Clínicas / Hospitais → Mensal
   (Exigência ANVISA + PMOC obrigatório)

O mais seguro? Ter um contrato de manutenção preventiva que cuida disso PRA VOCÊ. 😉

📲 Solicite seu orçamento: link na bio!
💬 Dúvida? Me chama no direct!

📌 Salva esse post pra consultar depois!

#FAQ #manutencao #arcondicionado #frequencia #dicaprofissional #climatizacao #residencial #comercial #clinica #PMOC #anvisa #contrato #manutencaopreventiva"""
    }
]

SEMANA_03 = [
    {
        "dia_semana": 0,  # Segunda
        "hora": 11,
        "minuto": 30,
        "tipo": "reels",
        "descricao": "Reels - Dica Rápida: Conta de Luz",
        "video_url": "URL_DO_VIDEO_REELS_AQUI",
        "cover_url": "",
        "caption": """⚡ Sabia que um ar-condicionado sujo gasta até 30% MAIS energia?

É sério. Quando o filtro e a serpentina estão sujos:
→ O compressor trabalha o dobro pra resfriar
→ O ar demora mais pra gelar
→ E a conta de luz? Vai lá pra cima 💸

É como dirigir com o freio de mão puxado.

A solução é simples: manutenção preventiva em dia.

✅ Resultado imediato:
• Equipamento resfria mais rápido
• Compressor descansa mais
• Conta de luz mais leve

📲 Quer economizar na conta de luz? Link na bio!
💬 Ou mande "ECONOMIA" no direct!

📌 Salva e manda pro financeiro da empresa! 😉

#economiaenergia #contadeluz #arcondicionado #manutencaopreventiva #sustentabilidade #economia #split #climatizacao #refrigeracao #energiaeletrica #dicadeeconomia"""
    },
    {
        "dia_semana": 1,  # Terça
        "hora": 18,
        "minuto": 0,
        "tipo": "carrossel",
        "descricao": "Carrossel - PMOC Obrigatório",
        "image_urls": [
            "URL_SLIDE_1_CAPA",
            "URL_SLIDE_2_OQUE",
            "URL_SLIDE_3_LEI",
            "URL_SLIDE_4_QUEM",
            "URL_SLIDE_5_SEM_PMOC",
            "URL_SLIDE_6_INCLUI",
            "URL_SLIDE_7_RESOLVE",
            "URL_SLIDE_8_CTA"
        ],
        "caption": """📋 PMOC: Sua empresa é obrigada por lei a ter!

Se o seu sistema de climatização tem capacidade acima de 60.000 BTUs (ou 5 TR), o PMOC é OBRIGATÓRIO.

⚖️ Base legal:
• Lei Federal 13.589/2018
• Resolução ANVISA nº 9

🚨 Sem PMOC, sua empresa está sujeita a:
❌ Multas pesadas da vigilância sanitária
❌ Interdição do estabelecimento
❌ Responsabilidade jurídica por doenças

A boa notícia: NÓS CUIDAMOS DE TUDO. ✅

📋 Elaboramos o documento
📅 Criamos o cronograma
🔧 Executamos as manutenções
📊 Fornecemos os relatórios

Deslize pra ver todos os detalhes ➡️

📲 Link na bio → Solicite seu PMOC!
💬 Mande "PMOC" no direct!

#PMOC #legislacao #anvisa #climatizacao #arcondicionado #obrigatorio #lei #empresa #escritorio #clinica #condominio #manutencao #manutencaopreventiva #vigilanciasanitaria"""
    },
    {
        "dia_semana": 3,  # Quinta
        "hora": 12,
        "minuto": 0,
        "tipo": "reels",
        "descricao": "Vídeo Antes e Depois - Bandeja Drenagem",
        "video_url": "URL_DO_VIDEO_ANTES_DEPOIS_AQUI",
        "cover_url": "",
        "caption": """🦠 A bandeja de drenagem que NINGUÉM vê...

Esse é o lugar perfeito para criação de:
• Mofo e bolor
• Fungos e bactérias
• Limo e biofilme

E tudo isso vai direto pro ar que você respira. Todos os dias. 😷

Na manutenção preventiva, a gente:
✅ Limpa completamente
✅ Higieniza com produto específico
✅ Aplica tratamento bactericida
✅ Desobstrui o dreno

Resultado: ZERO risco biológico + ZERO vazamento.

Sua empresa merece ar limpo.
Sua equipe merece saúde. ❤️

📲 Fale conosco pelo link na bio!
💬 Mande "QUERO" no direct!

#manutencao #arcondicionado #higienizacao #mofo #bacterias #saudenotrabalho #limpeza #PMOC #qualidadedoar #antesedepois #climatizacao"""
    },
    {
        "dia_semana": 4,  # Sexta
        "hora": 17,
        "minuto": 0,
        "tipo": "reels",
        "descricao": "Reels - Depoimento Cliente B2B",
        "video_url": "URL_DO_VIDEO_DEPOIMENTO_AQUI",
        "cover_url": "",
        "caption": """⭐ "Desde que contratamos o plano de manutenção, nunca mais tivemos problema com o ar."

Nosso contrato de manutenção preventiva inclui:
✅ Visitas programadas (mensal, trimestral ou semestral)
✅ Limpeza completa de todos os equipamentos
✅ Verificação técnica com medições
✅ Relatório fotográfico após cada visita
✅ Prioridade em chamados emergenciais
✅ Documentação PMOC inclusa

Resultado para o cliente:
→ Zero surpresas
→ Zero emergências
→ Conta de luz controlada
→ Equipe saudável

Quer ter essa tranquilidade também?

📲 Link na bio → Conheça nossos planos!
💬 Mande "CONTRATO" no direct!

#depoimento #contrato #manutencaopreventiva #arcondicionado #clientesatisfeito #planomanutencao #empresa #escritorio #climatizacao #confianca"""
    }
]

SEMANA_04 = [
    {
        "dia_semana": 0,  # Segunda
        "hora": 11,
        "minuto": 30,
        "tipo": "reels",
        "descricao": "Reels - Dica Rápida: Cheiro Ruim",
        "video_url": "URL_DO_VIDEO_REELS_AQUI",
        "cover_url": "",
        "caption": """🤢 Cheiro ruim ao ligar o ar-condicionado?

Isso não é "normal". É sinal de contaminação microbiológica.

O que está acontecendo:
→ Fungos crescendo na serpentina úmida
→ Bactérias se multiplicando no filtro
→ Mofo na bandeja de drenagem

Consequências:
❌ Rinite e sinusite
❌ Crises de asma
❌ Dores de cabeça
❌ Infecções respiratórias

A solução é simples e rápida:
✅ Higienização completa
✅ Tratamento bactericida
✅ Eliminação total do odor

Em 40 minutos, seu ar volta a ser puro e sem cheiro. 👃✨

📲 Link na bio → Agende sua higienização!
💬 Mande "CHEIRO" no direct!

📌 Marca aquele colega que vive reclamando do cheiro do ar!

#cheiroruim #arcondicionado #mofo #higienizacao #manutencao #saude #alergia #rinite #climatizacao #qualidadedoar #bacterias #limpezadear"""
    },
    {
        "dia_semana": 1,  # Terça
        "hora": 18,
        "minuto": 0,
        "tipo": "carrossel",
        "descricao": "Carrossel - Quanto Custa NÃO Manter",
        "image_urls": [
            "URL_SLIDE_1_CAPA",
            "URL_SLIDE_2_ENERGIA",
            "URL_SLIDE_3_CONSERTO",
            "URL_SLIDE_4_SAUDE",
            "URL_SLIDE_5_MULTAS",
            "URL_SLIDE_6_COMPARATIVO",
            "URL_SLIDE_7_CTA"
        ],
        "caption": """💸 Quanto custa NÃO fazer manutenção preventiva?

Muita gente acha que manutenção é gasto. Na verdade, é ECONOMIA.

Veja o custo de NÃO manter:

⚡ Energia: +30% na conta = R$ 2.400–4.800/ano a mais
🔧 Consertos: Compressor queimado = R$ 1.500–3.500
🏥 Saúde: Equipe doente = faltas + queda de produtividade
⚖️ Multas: Sem PMOC = até R$ 10.000+ em multas

TOTAL: R$ 5.000–15.000+/ano em prejuízos evitáveis.

Agora compara:
✅ Manutenção preventiva = investimento mensal acessível
✅ Zero surpresas
✅ Equipamento duradouro

Prevenir é SEMPRE mais barato. 💰

📲 Primeira avaliação GRATUITA — link na bio!
💬 Mande "PREVENIR" no direct!

#custobeneficio #economia #manutencaopreventiva #arcondicionado #prevencao #empresas #gestao #financeiro #contadeluz #climatizacao #PMOC #investimento"""
    },
    {
        "dia_semana": 3,  # Quinta
        "hora": 12,
        "minuto": 0,
        "tipo": "reels",
        "descricao": "Vídeo Antes e Depois - Condensadora Externa",
        "video_url": "URL_DO_VIDEO_ANTES_DEPOIS_AQUI",
        "cover_url": "",
        "caption": """⚠️ A unidade que TODO MUNDO esquece...

Todo mundo lembra de limpar o filtro. Mas e a condensadora? A unidade EXTERNA?

Essa aqui estava com 1 ANO sem manutenção:
❌ Serpentina entupida de poeira
❌ Folhas e insetos acumulados
❌ Compressor superaquecendo

Depois da nossa manutenção:
✅ Serpentina como nova
✅ Troca de calor eficiente
✅ Compressor protegido
✅ Vida útil prolongada

📲 Link na bio → Agende sua manutenção completa!
💬 Mande "EXTERNO" no direct!

📌 Vai lá conferir como está a unidade externa do seu ar. Te desafio! 😉

#condensadora #unidadeexterna #arcondicionado #manutencao #manutencaopreventiva #antesedepois #compressor #climatizacao #refrigeracao #split #vidautil"""
    },
    {
        "dia_semana": 4,  # Sexta
        "hora": 17,
        "minuto": 0,
        "tipo": "reels",
        "descricao": "Reels - FAQ: PMOC é Obrigatório?",
        "video_url": "URL_DO_VIDEO_FAQ_AQUI",
        "cover_url": "",
        "caption": """❓ "PMOC é obrigatório pra minha empresa?"

Resposta direta: se o seu sistema de climatização tem capacidade acima de 60.000 BTUs (ou 5 TR), SIM. É obrigatório por lei federal.

⚖️ Base legal:
• Lei 13.589/2018
• Resolução ANVISA nº 9

🚨 Sem PMOC:
❌ Multa da vigilância sanitária
❌ Interdição do estabelecimento
❌ Responsabilidade jurídica por doenças

A boa notícia: NÓS CUIDAMOS DE TUDO! ✅
📋 Elaboramos o documento
📅 Criamos o cronograma
🔧 Executamos as manutenções

📲 Manda "PMOC" no direct que te explico!
🔗 Ou solicite pelo link na bio!

📌 Marca o gestor/síndico que precisa ver isso!

#PMOC #obrigatorio #lei #anvisa #vigilanciasanitaria #arcondicionado #climatizacao #empresas #escritorio #clinica #condominio #legislacao #manutencao"""
    }
]

TODAS_SEMANAS = {
    1: SEMANA_01,
    2: SEMANA_02,
    3: SEMANA_03,
    4: SEMANA_04
}


def gerar_conteudo(semana_numero):
    """Gera o arquivo conteudo_semanal.json para a semana especificada"""

    if semana_numero not in TODAS_SEMANAS:
        print(f"❌ Semana {semana_numero} não existe! Escolha entre 1, 2, 3 ou 4.")
        return

    conteudo = TODAS_SEMANAS[semana_numero]

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(conteudo, f, indent=2, ensure_ascii=False)

    print(f"\n✅ Conteúdo da Semana {semana_numero} gerado com sucesso!")
    print(f"📄 Arquivo: {OUTPUT_PATH}")
    print(f"📊 Posts: {len(conteudo)}")
    print("\n📋 Posts gerados:")

    dia_nome = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]
    for post in conteudo:
        print(f"   • {dia_nome[post['dia_semana']]} {post['hora']:02d}:{post['minuto']:02d} "
              f"— {post['descricao']} ({post['tipo'].upper()})")

    print(f"\n⚠️  IMPORTANTE: Substitua as URLs placeholder no arquivo!")
    print("   - Vídeos: faça upload para uma CDN pública (ex: Cloudinary, AWS S3)")
    print("   - Imagens dos carrosséis: crie no Canva e faça upload")
    print(f"\n🚀 Próximo passo: python agendar_semana.py --preview")


def main():
    # Determinar qual semana gerar
    semana = 1  # Padrão

    if "--semana" in sys.argv:
        idx = sys.argv.index("--semana")
        if idx + 1 < len(sys.argv):
            try:
                semana = int(sys.argv[idx + 1])
            except ValueError:
                print("❌ Número de semana inválido!")
                return

    print("\n" + "=" * 60)
    print("📝 GERADOR DE CONTEÚDO SEMANAL")
    print("=" * 60)

    gerar_conteudo(semana)


if __name__ == "__main__":
    main()
