# DeepSeek Local Test — Rodando IA do Hugging Face na sua própria máquina

Este repositório mostra como **rodar um modelo DeepSeek localmente**, usando apenas **Python + Transformers**,  
sem precisar de chave de API ou conexão constante com a internet.

O exemplo usa o modelo **[`deepseek-coder-1.3b-instruct`](https://huggingface.co/deepseek-ai/deepseek-coder-1.3b-instruct)**, disponível no [Hugging Face](https://huggingface.co/deepseek-ai) — a maior plataforma de modelos de IA de código aberto do mundo.

---

## 🚀 Por que usar o Hugging Face?
O [Hugging Face](https://huggingface.co) é um repositório global que concentra:
- **Milhares de modelos open-source** de linguagem, visão, áudio, etc.
- **Facilidade de acesso** — basta o nome do modelo para carregá-lo no seu código.
- **Comunidade ativa** — com contribuições, exemplos e melhorias constantes.
- **Liberdade** para baixar e rodar modelos localmente, sem depender de um único provedor.

Ao usar o Hugging Face:
- Você tem **acesso direto às versões oficiais** do DeepSeek.
- Pode **trocar de modelo** em uma linha de código, explorando outros tamanhos e finalidades.
- Consegue **comparar desempenho e qualidade** entre variantes.

---

## 💡 Por que explorar as IAs do DeepSeek?
A DeepSeek ganhou destaque por criar modelos que combinam:
- **Qualidade e custo-benefício** — desempenho comparável a modelos maiores, mas mais leves.
- **Versões especializadas** — como o *DeepSeek Coder* para programação e o *DeepSeek R1* para raciocínio lógico.
- **Disponibilidade open-source** — facilitando testes e adaptações para uso próprio.
- **Variedade de tamanhos** — de 1.3B a mais de 60B parâmetros, para diferentes capacidades de hardware.

---

## ⚖️ Prós e Contras de rodar localmente

**Vantagens:**
- ✅ Sem chave de API ou dependência de serviços pagos.
- ✅ Privacidade total — os dados não saem do seu computador.
- ✅ Funciona offline depois de baixar o modelo.
- ✅ Controle total sobre parâmetros e comportamento.

**Limitações:**
- ⚠ Mais lento em CPU (comparado a rodar na nuvem).
- ⚠ Consome RAM e espaço — o modelo 1.3B ocupa cerca de 2 GB.
- ⚠ Qualidade inferior a modelos muito maiores.

---

## 🛠 Requisitos
- **Python 3.9+**
- **Internet** na primeira execução (para baixar o modelo do Hugging Face).
- Pelo menos **4 GB de RAM livre** para rodar o modelo 1.3B.

---

## 📸 Demonstração

Prompt usado:
```python
prompt = "Explique o que é uma variável em Python e dê um exemplo."
```

## 🏃‍♂️ Como executar ✅
## MODEL_ID = "deepseek-ai/deepseek-coder-1.3b-instruct"
-- DeepSeek Hugging Face Coder 1.3b Instruct

Clone este repositório:

git clone https://github.com/agnaldoars/DeepSeek-Hugging-Face-Coder-1-3b.git
cd deepseek-local-test

## Crie e ative um ambiente virtual (opcional)✅:
```python
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
# .venv\Scripts\activate    # Windows
```

## Instale as dependências ✅:
```python
pip install torch transformers hf_xet
```

Execute:

python deepseek_local_light_fixed.py

## 🔄 Trocar de modelo

Para experimentar outro modelo do DeepSeek (ex.: versão maior ou R1):

MODEL_ID = "deepseek-ai/deepseek-r1-7b"

Lista de modelos: huggingface.co/deepseek-ai

## 📚 Referências
[🤗 Hugging Face Space](https://huggingface.co/spaces/deepseek-ai/deepseek-coder-33b-instruct)
[Hugging Face](https://huggingface.co/)
[DeepSeek no Hugging Face](https://huggingface.co/deepseek-ai)
[Documentação Transformers](https://huggingface.co/docs/transformers/index)
