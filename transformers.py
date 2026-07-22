import pandas as pd
import numpy as np
import datetime as dt
from sklearn.base import BaseEstimator, TransformerMixin

# Essa classe está sendo criada com o objetivo de tratar os valores corrompidos da coluna estimated_salary

class SalaryCleaner(BaseEstimator,TransformerMixin):

    def fit(self, X, y = None):
        return self

    def transform(self, X):
        X = X.copy()

        def fix_salary(val):

            # Tratamento de valores ausentes. Se houver algum valor NA, ele vai ser contabilizado como ausente
            if pd.isna(val):
                return np.nan

            # Tratamento para valores numéricos
            if isinstance(val,(int,float, np.integer, np.floating)):
                return val

            # Tratamento para os valores lidos como data
            if isinstance(val,(pd.Timestamp, dt.datetime, dt.date)):
                return float(val.year) + float(val.month) / 100.0

            # Tratamento para se o valor está no formato YYYY-MM-DD
            if isinstance(val,str):

                try:
                    date_value = dt.datetime.strptime(val,"%Y-%m-%d")
                    return date_value.year + date_value.month / 100
                except ValueError:
                    pass

                # Tratamento para números que chegaram como texto
                try:
                    return float(val)
                except ValueError:
                    return np.nan

            return np.nan

        X['estimated_salary'] = X['estimated_salary'].apply(fix_salary)

        return X




#if __name__ == "__main__":
#    example = pd.DataFrame({
#        "estimated_salary": [
#            101348.88,
#           "5566-06-01",
#           pd.Timestamp("7000-12-01"),
#            "80000.50",
#            None
#        ]
#    })

#    cleaner = SalaryCleaner()

#   print("Antes:")
#    print(example)

#   print("\nDepois:")
#    print(cleaner.fit_transform(example))