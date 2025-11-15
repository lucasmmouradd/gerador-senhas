"""
Gerador de Senhas Seguras
Um gerador simples e limpo de senhas aleatórias em Python.
"""

import random
import string


def gerar_senha(tamanho=12, incluir_maiusculas=True, incluir_minusculas=True, 
                incluir_numeros=True, incluir_especiais=True):
    """
    Gera uma senha aleatória com base nos parâmetros fornecidos.
    
    Args:
        tamanho (int): Tamanho da senha (padrão: 12)
        incluir_maiusculas (bool): Incluir letras maiúsculas (A-Z)
        incluir_minusculas (bool): Incluir letras minúsculas (a-z)
        incluir_numeros (bool): Incluir números (0-9)
        incluir_especiais (bool): Incluir caracteres especiais (!@#$%...)
    
    Returns:
        str: Senha gerada aleatoriamente
    """
    # Define os caracteres disponíveis baseado nas opções
    caracteres = ""
    
    if incluir_maiusculas:
        caracteres += string.ascii_uppercase  # A-Z
    
    if incluir_minusculas:
        caracteres += string.ascii_lowercase  # a-z
    
    if incluir_numeros:
        caracteres += string.digits  # 0-9
    
    if incluir_especiais:
        caracteres += string.punctuation  # !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~
    
    # Verifica se pelo menos um tipo de caractere foi selecionado
    if not caracteres:
        raise ValueError("Você deve selecionar pelo menos um tipo de caractere!")
    
    # Gera a senha aleatória
    senha = ''.join(random.choice(caracteres) for _ in range(tamanho))
    
    return senha


def main():
    """
    Função principal que interage com o usuário.
    """
    print("=" * 50)
    print("    GERADOR DE SENHAS SEGURAS")
    print("=" * 50)
    print()
    
    # Solicita o tamanho da senha
    try:
        tamanho = int(input("Digite o tamanho da senha (padrão: 12): ") or "12")
        if tamanho < 1:
            print("Tamanho inválido! Usando padrão: 12")
            tamanho = 12
    except ValueError:
        print("Valor inválido! Usando padrão: 12")
        tamanho = 12
    
    # Solicita as opções de caracteres
    print("\nOpções de caracteres (pressione Enter para usar o padrão):")
    
    incluir_maiusculas = input("Incluir letras MAIÚSCULAS? (S/n): ").lower() != 'n'
    incluir_minusculas = input("Incluir letras minúsculas? (S/n): ").lower() != 'n'
    incluir_numeros = input("Incluir números? (S/n): ").lower() != 'n'
    incluir_especiais = input("Incluir caracteres especiais? (S/n): ").lower() != 'n'
    
    # Gera a senha
    try:
        senha = gerar_senha(
            tamanho=tamanho,
            incluir_maiusculas=incluir_maiusculas,
            incluir_minusculas=incluir_minusculas,
            incluir_numeros=incluir_numeros,
            incluir_especiais=incluir_especiais
        )
        
        print("\n" + "=" * 50)
        print(f"Sua senha gerada: {senha}")
        print("=" * 50)
        
    except ValueError as e:
        print(f"\nErro: {e}")


if __name__ == "__main__":
    main()

