# Roteiro 001: Ollama + Python: Criando seu primeiro agente local sem custos de API

Canal: IA Local para Negócios (Andrey Lopes)
Duração: 15 minutos

## 1. HOOK (00:00 - 00:30)
[VISUAL: Terminal com texto sendo digitado por IA]

ÁUDIO: "Imagine ter a potência de um modelo de linguagem avançado rodando dentro da sua empresa, processando seus dados sensíveis, sem pagar um centavo por token e sem que nenhum dado saia do seu servidor. Hoje eu vou te mostrar como tirar a IA da nuvem e colocá-la para trabalhar localmente usando Ollama e Python. O fim da dependência de APIs caras começa agora."

## 2. PROBLEMA (00:30 - 01:30)
[VISUAL: Sites de faturamento de APIs com preços subindo]

ÁUDIO: "A maioria dos empreendedores quer automatizar processos, mas esbarra em dois muros. Primeiro: o custo variável — se o negócio cresce e você processa milhares de documentos via API, a conta assusta. Segundo: a privacidade — você realmente quer enviar a planilha de faturamento ou os dados dos seus clientes para um servidor nos EUA?"

## 3. O QUE VOCÊ VAI APRENDER (01:30 - 02:00)
[VISUAL: Lista animada com checkmarks]

ÁUDIO: "Você vai aprender:
- Como instalar e configurar o Ollama
- Como conectar Python ao Ollama
- Como transformar um chat em um Agente com objetivo de negócio
Tudo rodando 100% offline."

## 4. DESENVOLVIMENTO (02:00 - 12:00)

### Bloco 1: Instalando o Ollama (02:00 - 05:00)
[VISUAL: Gravação de tela — ollama.com]

ÁUDIO: "O Ollama é o 'Docker' dos modelos de linguagem. Baixe para seu sistema e no terminal digite:
ollama run llama3

Dica: Se não tem GPU, roda na CPU — mais lento, mas funciona."

### Bloco 2: Python e Integração (05:00 - 08:00)
[VISUAL: VS Code — arquivo .py]

```python
import ollama
response = ollama.chat(model='llama3', messages=[
    {'role': 'user', 'content': 'Olá, quem é você?'}
])
print(response['message']['content'])
```

ÁUDIO: "Não há chave de API, não há login, não há cobrança. É sua máquina conversando com ela mesma."

### Bloco 3: Agente de Negócios (08:00 - 12:00)
[VISUAL: Diagrama Chat vs Agente]

```python
system_prompt = "Você é um analista de CX sênior. Extraia: 1. Sentimento, 2. Problema Principal, 3. Ação Sugerida."

feedback = "O produto é ótimo, mas a entrega demorou duas semanas e o suporte não respondeu!"

response = ollama.chat(model='llama3', messages=[
    {'role': 'system', 'content': system_prompt},
    {'role': 'user', 'content': feedback}
])
```

ÁUDIO: "A IA não está conversando — está processando dados conforme uma regra de negócio. Isso é o início de um agente autônomo."

## 5. RESULTADO (12:00 - 13:00)
[VISUAL: Tela dividida — texto bruto vs output limpo]

ÁUDIO: "Sentimento: Negativo | Problema: Logística/Suporte | Ação: Cupom de Desconto. Você criou uma ferramenta de Business Intelligence privada e gratuita."

## 6. CTA (13:00 - 15:00)
[VISUAL: Andrey para câmera]

ÁUDIO: "No próximo vídeo: como dar memória de longo prazo ao agente usando bancos vetoriais locais. Se você quer saber onde a IA local se encaixa na sua operação, link na descrição para diagnóstico gratuito. Inscreva-se no canal IA Local para Negócios!"
