from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer

# Importamndo o transformador customizado
from transformers import SalaryCleaner


def build_processor():

    # Pipeline para os dados numéricos
    num_pipeline = Pipeline([
        ('salarycleaner' , SalaryCleaner()),
        ('imputer',SimpleImputer(strategy='median')),
        ('scaler', StandardScaler())
    ])

    # Pipeline para dados Categóricos
    cat_pipeline = Pipeline([
        ('imputer',SimpleImputer(strategy='most_frequent')),
        ('onehot',OneHotEncoder(handle_unknown='ignore'))
    ])

    # Listagem de colunas
    num_columns = ['credit_score', 'age', 'tenure', 'balance', 'products_number', 'estimated_salary']
    cat_columns = ['country', 'gender']
    passthrough_columns = ['credit_card','active_member']

    preprocessor = ColumnTransformer(
        transformers=[
            ('num', num_pipeline, num_columns),
            ('cat', cat_pipeline, cat_columns),
            ('bin', 'passthrough', passthrough_columns)
        ]
    )

    return preprocessor