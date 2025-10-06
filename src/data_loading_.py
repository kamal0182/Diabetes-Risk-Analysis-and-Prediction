import pandas as pd 
# Fonctions pour importer et inspecter les données
def data_loading(file_path) -> pd.DataFrame :
    data=  pd.read_csv(file_path)
    print(f"data loaded succefully \n data info  : \n   \t number of Columns  : {data.shape[0]} \n \t number of rows  : {data.shape[1]} ")
    return data
if __name__ == "__main__" : 
    data_loading('dataset/raw/dataset-diabete-68e2810ab0d7e949117525.csv')