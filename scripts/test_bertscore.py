import os
import json
import sys
from dotenv import load_dotenv
from bert_score import score

# Adiciona o diretório raiz ao path para importar a app
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app.rag_engine import ApiculturaRAG

load_dotenv()

def main():
    print("🚀 Iniciando Teste de Qualidade com BERTScore (Versão Final: BERT-PT)...")
    
    # 1. Inicializa Motor RAG (Padrão BERT-PT)
    motor = ApiculturaRAG()
    
    # 2. Carrega Ground Truth
    with open(os.path.join("data", "ground_truth.json"), "r", encoding="utf-8") as f:
        data_gt = json.load(f)
    
    candidatos = []
    referencias = []
    ids = []
    perguntas = []

    for item in data_gt["perguntas"]:
        q = item["pergunta"]
        ref = item["referencia"]
        
        print(f"\n🔍 Gerando resposta para: {q}")
        resultado = motor.gerar_resposta(q)
        
        candidatos.append(resultado["resposta"])
        referencias.append(ref)
        ids.append(item["id"])
        perguntas.append(q)

    # 3. Calcula BERTScore
    print("\n⚖️ Calculando métricas BERTScore (isso pode levar alguns segundos)...")
    # Usando o modelo bert-base-multilingual-cased para o cálculo do score
    P, R, F1 = score(candidatos, referencias, lang="pt", verbose=True)

    # 4. Gera Relatório
    output_file = "bertscore_results.md"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("# Resultados de Avaliação BERTScore\n\n")
        f.write("Este relatório avalia a precisão semântica das respostas da versão final do projeto (`RAG + BERT-PT`) em relação a um gabarito técnico extraído dos manuais.\n\n")
        
        f.write("| ID | Pergunta | Precision | Recall | F1-Score |\n")
        f.write("| :--- | :--- | :--- | :--- | :--- |\n")
        
        for i in range(len(ids)):
            f.write(f"| {ids[i]} | {perguntas[i]} | {P[i]:.4f} | {R[i]:.4f} | {F1[i]:.4f} |\n")
        
        f.write(f"\n**Média Geral F1-Score: {F1.mean():.4f}**\n\n")
        f.write("---\n\n")
        f.write("## Detalhamento das Respostas vs Referência\n\n")
        
        for i in range(len(ids)):
            f.write(f"### Questão {ids[i]}\n")
            f.write(f"**Pergunta:** {perguntas[i]}\n\n")
            f.write(f"**📖 Referência (Ground Truth):**\n{referencias[i]}\n\n")
            f.write(f"**🤖 Resposta do Sistema:**\n{candidatos[i]}\n\n")
            f.write("---\n")

    print(f"✅ Teste concluído! Relatório salvo em {output_file}")

if __name__ == "__main__":
    main()
