### Bank Churn Prediction Project 🏦
Este projeto implementa uma solução de Machine Learning para prever a rotatividade (churn) de clientes bancários, seguindo a metodologia do livro "Mãos à Obra: Machine Learning" de Aurélien Géron. Também tem como objetivo de implementar a minha primeira Random Forest.

#### 📁 Estrutura do Projeto
- `BankCustomerChurnPrediction.xlsx`: Dataset original.
- `schema.sql`: Definição da estrutura da tabela SQLite.
- `query.sql`: Consulta SQL para extração dos dados selecionados.
- `data_loader.py`: Script para carga de dados (Excel para SQL).
- `data_splitter.py`: Divisão estratificada dos dados (Treino/Teste).
- `transformers.py`: Transformadores customizados (Limpeza do `estimated_salary`).
- `preprocessing.py`: Pipeline de pré-processamento (Escalonação e One-Hot Encoding).
- `model_trainer_baseline.py`: Script principal de treinamento sem a otimização de hiperparâmetros.
- `model_trainer_optimized.py`: Script principal de treinamento e otimização de hiperparâmetros.

#### 🚀 Como Executar
1. Certifique-se de ter as bibliotecas instaladas: `pandas`, `scikit-learn`, `openpyxl`.
2. Execute o script principal:
   ```bash
   python model_trainer_optimized.py


#### --- RESULTADOS APRESENTADOS ---

Relatório de Classificação:
              precision    recall  f1-score   support

           0       0.91      0.87      0.89      1593
           1       0.56      0.68      0.61       407

    accuracy                           0.83      2000
   macro avg       0.74      0.77      0.75      2000
weighted avg       0.84      0.83      0.83      2000

ROC-AUC Score: 0.8579   

#### CONCLUSÃO 

O modelo final atingiu um equilíbrio estratégico entre Precisão e Recall, sendo especialmente eficaz na identificação de clientes em risco.

- `Poder de Identificação:` Com um Recall de 0.68, o banco agora é capaz de detectar quase 70% dos clientes que pretendem cancelar seus serviços. Isso representa uma melhoria significativa em relação ao modelo baseline, que tinha um Recall de 0.56, permitindo ações proativas de retenção.
- `Qualidade da Separação:` O ROC-AUC de 0.8579 confirma que o modelo possui uma alta capacidade de distinguir entre clientes fiéis e potenciais churners, mantendo uma performance robusta.
- `Metodologia:` A utilização de um Pipeline profissional garantiu que todo o pré-processamento (incluindo a limpeza customizada de dados via SQL e o tratamento de outliers) fosse encapsulado junto ao modelo. Isso evita o vazamento de dados (data leakage) e facilita a implementação em ambiente de produção.

Como este projeto marca a implementação da minha primeira Random Forest, ele demonstra como o ajuste fino de hiperparâmetros e a escolha da métrica correta (Recall vs. Acurácia) são fundamentais para resolver problemas de negócios reais onde as classes são desbalanceadas.