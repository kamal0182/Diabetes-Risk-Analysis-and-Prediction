#Fonctions d'analyse exploratoire et visualisations
import pandas as pd
def Eda(data) -> pd.DataFrame :
    mv = data.isnull()
    print(mv)
    print(data.dtypes)
    df_cleaned = data.drop_duplicates()
    print("descriptive statistic of data  \n :" ,  data.describe())
    return df_cleaned 
 