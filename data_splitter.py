from sklearn.model_selection import train_test_split

def split_data(df, target_col: str = 'churn', test_size: float = 0.2, random_state: int = 42):

    X = df.drop(columns = [target_col, 'customer_id'])
    y = df[target_col]

    X_train, X_test, y_train, y_test = train_test_split(X,y,
                                                        test_size = test_size,
                                                        random_state = random_state,
                                                        stratify = y
                                                        )


    # Verificação da proporção
    print(f"Treino: {y_train.value_counts(normalize = True).to_dict()}")
    print(f"Test: {y_test.value_counts(normalize = True).to_dict()}")

    return X_train, X_test, y_train, y_test