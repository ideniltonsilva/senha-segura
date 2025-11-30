# Gerador de Senhas Seguras (Python)

Este projeto é um **gerador de senhas seguras** via linha de comando (CLI), usando `secrets` para aleatoriedade criptográfica e cálculo de entropia aproximada.

## 🚀 Como usar

```bash
# Gerar 1 senha padrão (16 caracteres)
python gerador_senhas_cli.py

# Gerar 5 senhas de 20 caracteres, sem símbolos e evitando ambíguos
python gerador_senhas_cli.py -n 5 -t 20 --sem-simbolos --evitar-ambiguos

# Gerar 1 senha de 24 caracteres, apenas letras e dígitos, sem requisitos mínimos
python gerador_senhas_cli.py -t 24 --sem-simbolos --sem-requisitos
```

## ⚙️ Opções
- `-n` ou `--numero`: Quantas senhas gerar (padrão: 1)
- `-t` ou `--tamanho`: Tamanho da senha (padrão: 16)
- `--sem-minusculas`: Não incluir letras minúsculas
- `--sem-maiusculas`: Não incluir letras maiúsculas
- `--sem-digitos`: Não incluir dígitos
- `--sem-simbolos`: Não incluir símbolos
- `--evitar-ambiguos`: Evitar caracteres ambíguos (ex.: `l`, `1`, `I`, `0`, `O`)
- `--sem-requisitos`: Não exigir ao menos um de cada tipo selecionado

## 🔒 Segurança
- Usa o módulo `secrets` para aleatoriedade criptograficamente segura.
- Embaralha os caracteres para evitar padrões previsíveis.
- Calcula entropia aproximada: `H ≈ tamanho * log2(|alfabeto|)`.

## 📄 Licença
Este projeto é licenciado sob a **MIT License**. Veja o arquivo `LICENSE` para detalhes.

## 🧩 Próximos passos (idéias)
- Adicionar modo **passphrase** (frases-senha) com lista de palavras.
- Exportar senhas para **CSV** (com timestamp e parâmetros usados).
- Empacotar como **pacote Python** (`pip install`).

## 🗂️ Como publicar no GitHub
1. Crie um repositório, por exemplo: `gerador-senhas-python`.
2. No terminal, dentro da pasta do projeto:
   ```bash
   git init
   git add gerador_senhas_cli.py README.md LICENSE .gitignore
   git commit -m "Adiciona gerador de senhas CLI"
   git branch -M main
   git remote add origin https://github.com/SEU_USUARIO/gerador-senhas-python.git
   git push -u origin main
   ```
