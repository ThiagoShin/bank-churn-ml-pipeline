import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score
from sklearn.model_selection import RandomizedSearchCV
import joblib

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
            class_weight='balanced',
            random_state=42
        ))
    ])

    # Confirando o otimizador (Randomizer Search)
    param_dist = {
        'model__n_estimators':[100,200,500],
        'model__max_depth': [None,10,20,30],
        'model__min_samples_split': [2,5,10],
        'model__min_samples_leaf': [1,2,4],
        'model__bootstrap':[True,False]
    }

    # Iniciando buscam de hiperparâmetros
    rnd_search = RandomizedSearchCV(
        full_pipeline,
        param_distributions=param_dist,
        n_iter=10,
        cv=5,
        scoring='recall',
        random_state=42,
        n_jobs=-1
    )

    # Treinamento
    print('Treinando o modelo')
    rnd_search.fit(X_train,y_train)
    best_model = rnd_search.best_estimator_

    print("\n--- RESULTADOS FINAIS ---")
    y_pred = best_model.predict(X_test)
    y_probs = best_model.predict_proba(X_test)[:, 1]
    print("\nRelatório de Classificação:")
    print(classification_report(y_test, y_pred))

    print(f"ROC-AUC Score: {roc_auc_score(y_test, y_probs):.4f}")

    model_filename = 'churn_model_v1.pkl'
    joblib.dump(best_model, model_filename)
    print(f"\nModelo salvo com sucesso em: {model_filename}")

    return best_model

if __name__ == "__main__":
    trained_model = run_training_pipeline()