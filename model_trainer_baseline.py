import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score

# Importando nossos módulos customizados
from data_loader import load_data
from data_splitter import split_data
from preprocessing import build_processor


def run_training_pipeline():

    # Carregando dados via SQL
    print("Carregando dados via SQL")
    df = load_data(
        excel_file= 'BankCustomerChurnPrediction.xlsx',
        schema_file='schema.sql',
        query_file='query.sql'
    )

    # Divisão dos dados em treino e teste
    print("Dividindo os dados em treino e teste")
    X_train, X_test, y_train, y_test = split_data(df)

    # Construindo o Pré-processador
    print("Construindo o Pipeline de pré-processamento")
    preprocessor = build_processor()

    # Construindo o Pipeline final + Criação do modelo
    full_pipeline = Pipeline([
        ('preprocessor',preprocessor),
        ('model',RandomForestClassifier(
            n_estimators=100,
            class_weight='balanced',
            random_state=42,
            n_jobs=-1
        ))
    ])

    # Treinamento
    print('Treinando o modelo')
    full_pipeline.fit(X_train,y_train)

    print("\n--- RESULTADOS FINAIS ---")
    y_pred = full_pipeline.predict(X_test)
    y_probs = full_pipeline.predict_proba(X_test)[:, 1]
    print("\nRelatório de Classificação:")
    print(classification_report(y_test, y_pred))

    print(f"ROC-AUC Score: {roc_auc_score(y_test, y_probs):.4f}")

    return full_pipeline

if __name__ == "__main__":
    trained_model = run_training_pipeline()