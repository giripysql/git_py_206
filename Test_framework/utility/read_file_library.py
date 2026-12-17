import pandas as pd

def read_file(file_path, file_type, user_sep, user_header,env='qa'):
    if file_type == 'CSV':
        df = pd.read_csv(file_path,sep=user_sep, header=user_header)
    elif file_type == 'EXCEL':
        df = pd.read_excel(file_path, header=user_header)
    elif file_type == 'TXT':
        df = pd.read_csv(file_path,sep=user_sep, header=user_header)
    elif file_type == 'PARQUET':
        df = pd.read_parquet(file_path)
    elif file_type == 'JSON':
        df = pd.read_json(file_path)
    else:
        print("user entered format is not supported. Plz try csv,txt, excel, parquet,json")

    return df




