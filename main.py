import pdfplumber
import re

# Ela recebe um parâmetro: o caminho do arquivo que queremos ler.
def extrair_dados_do_pdf(caminho_do_arquivo):
    """
    Esta função abre um arquivo PDF, extrai todo o seu texto e
    procura pelo valor total e data de vencimento.
    """
    print(f"--- Lendo o arquivo: {caminho_do_arquivo} ---")
    
    texto_completo = ""
    try:
        with pdfplumber.open(caminho_do_arquivo) as pdf:
            for pagina in pdf.pages:
                texto_da_pagina = pagina.extract_text()
                if texto_da_pagina:
                    texto_completo += texto_da_pagina + "\n"
    except FileNotFoundError:
        print(f"ERRO: O arquivo '{caminho_do_arquivo}' não foi encontrado.")
        return None, None # Retorna dois Nones se o arquivo não for encontrado

    # A lógica de extração com Regex 
    valor = None
    vencimento = None

    padrao_valor = r"R\$\s*([\d.,]+)"
    match_valor = re.search(padrao_valor, texto_completo)
    if match_valor:
        valor = match_valor.group(1)

#    - VENCIMENTO: Procura a palavra "VENCIMENTO" (ignorando se é maiúscula ou minúscula com re.IGNORECASE)
    #    - .*: Procura por qualquer caractere (espaços, dois pontos, etc.) entre a palavra e a data
    #    - (\d{2}\/\d{2}\/\d{4}): Captura a data no formato DD/MM/AAAA
    padrao_vencimento = r"VENCIMENTO.*(\d{2}\/\d{2}\/\d{4})"
    match_vencimento = re.search(padrao_vencimento, texto_completo, re.IGNORECASE)
    if match_vencimento:
        vencimento = match_vencimento.group(1)

    # A função devolve os valores encontrados
    return valor, vencimento

# --- FIM DA FUNÇÃO ---

if __name__ == "__main__":
    
    # 1. Definimos o nome do arquivo que queremos analisar
    arquivo_para_analisar = "conta_real.pdf"

    # 2. CHAMAMOS nossa função para fazer o trabalho pesado
    #    Os valores que a função retornar serão guardados nas variáveis 'valor_extraido' e 'vencimento_extraido'
    valor_extraido, vencimento_extraido = extrair_dados_do_pdf(arquivo_para_analisar)

    # 3. Exibimos os resultados que a função nos devolveu
    print("\n--- DADOS EXTRAÍDOS ---")
    print(f"Valor: {valor_extraido}")
    print(f"Vencimento: {vencimento_extraido}")
    print("-----------------------")

    # Exemplo de como reutilizar a função com outro arquivo!
    # valor_outro, vencimento_outro = extrair_dados_do_pdf("outro_arquivo.pdf")
    # print(f"\nValor Outro: {valor_outro}, Vencimento Outro: {vencimento_outro}")