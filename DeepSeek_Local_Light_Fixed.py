from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

# 1. Modelo menor, instruído para responder perguntas
#    Link: https://huggingface.co/deepseek-ai/deepseek-coder-1.3b-instruct
MODEL_ID = "deepseek-ai/deepseek-coder-1.3b-instruct"

# 2. Carregar tokenizer
tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)

# 3. Carregar modelo em CPU (sem precisar de accelerate)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_ID,
    torch_dtype=torch.float32,  # formato numérico compatível com CPU
    low_cpu_mem_usage=True,  # reduz uso de RAM na carga
)

# 4. Prompt simples para teste
prompt = "Explique o que é uma variável em Python e dê um exemplo."

# 5. Tokenizar entrada
inputs = tokenizer(prompt, return_tensors="pt")

# 6. Gerar resposta
outputs = model.generate(
    **inputs,
    max_new_tokens=100,  # controla tamanho da resposta
    temperature=0.6,  # controla criatividade
    do_sample=True  # habilita variação nas respostas
)

# 7. Decodificar e imprimir
result = tokenizer.decode(outputs[0], skip_special_tokens=True)

print("\n=== Resposta do Modelo ===\n")
print(result)
