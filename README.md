# 🔐 Gerador de Senhas Seguras

Um gerador de senhas simples, limpo e bem documentado em Python, perfeito para estudos e aprendizado.

## 📋 Descrição

Este projeto é um gerador de senhas aleatórias que permite personalizar:
- Tamanho da senha
- Inclusão de letras maiúsculas (A-Z)
- Inclusão de letras minúsculas (a-z)
- Inclusão de números (0-9)
- Inclusão de caracteres especiais (!@#$%...)

## 🚀 Como Usar

### Requisitos
- Python 3.6 ou superior

### Execução

1. Clone ou baixe este repositório
2. Execute o arquivo Python:

```bash
python gerador_senhas.py
```

3. Siga as instruções na tela para personalizar sua senha

### Exemplo de Uso Programático

Você também pode usar a função `gerar_senha()` diretamente no seu código:

```python
from gerador_senhas import gerar_senha

# Senha simples com tamanho padrão (12 caracteres)
senha = gerar_senha()
print(senha)

# Senha personalizada
senha_forte = gerar_senha(
    tamanho=16,
    incluir_maiusculas=True,
    incluir_minusculas=True,
    incluir_numeros=True,
    incluir_especiais=True
)
print(senha_forte)

# Senha apenas com letras e números
senha_simples = gerar_senha(
    tamanho=10,
    incluir_maiusculas=True,
    incluir_minusculas=True,
    incluir_numeros=True,
    incluir_especiais=False
)
print(senha_simples)
```

## 📚 Estrutura do Código

O código está organizado de forma clara e comentada:

- **`gerar_senha()`**: Função principal que gera a senha baseada nos parâmetros
- **`main()`**: Função que interage com o usuário via terminal
- **Módulos utilizados**: `random` e `string` (bibliotecas padrão do Python)

## 🎓 Conceitos Aprendidos

Este projeto demonstra:
- Uso de funções em Python
- Manipulação de strings
- Uso de módulos padrão (`random`, `string`)
- Tratamento de erros com `try/except`
- Documentação com docstrings
- Interação com o usuário via `input()`
- Boas práticas de código limpo

## 📝 Licença

Este projeto é livre para uso e estudo.

## 👤 Autor

Criado para fins educacionais e estudo.

