import pandas as pd
import os
import logging
from sklearn.model_selection import train_test_split
import yaml

log_path = 'logs'

os.makedirs (log_path, exist_ok = True)

logger = logging.getLogger('data ingestion')
logger.setLevel('DEBUG')

console_handler = logging.StreamHandler()
console_handler.setLevel('DEBUG')

log_path = os.path.join(log_path, 'data_ingestion.log')
file_handler = logging.FileHandler(log_path)
file_handler.setLevel('DEBUG')

formatter = logging.Formatter('%(asctime)s -%(name)s -%(levelname)s - %(message)s')
console_handler.setFormatter(formatter)
file_handler.setFormatter(formatter)


logger.addHandler(console_handler)
logger.addHandler(file_handler)

def save_data(train_data, test_data,datapath):

    try:
        path = os.path.join(datapath,'raw_data')
        os.makedirs(path, exist_ok= True)

        train_data.to_csv(os.path.join(path,"train.csv"),index = False)
        test_data.to_csv(os.path.join(path,"test.csv"),index = False)

        logger.debug('train test data stored')
    
    except Exception as e:
        logger.error('train test not saved for error %s',e)
        raise


def load_csv(datapath):
    try:
        df = pd.read_csv(datapath)
        logger.debug('dada loaded from %s', datapath)
        return df
    
    except Exception as e:
        logger.error('unexpected error %s', e)
        raise
    
import yaml

def load_yaml (filepath:str):
    try:
        with open(filepath, 'r') as file:
            params = yaml.safe_load(file)
            logger.debug('parameter loaded from %s', filepath)
            return params    
        
    except Exception as e:
        logger.error('unexpected error as %s',e)
        raise

def main():
    try:
        path = 'https://raw.githubusercontent.com/aninmath/Titanic_dataset_dvc_pipeline/refs/heads/main/experiments/Titanic-Dataset.csv'
        df = load_csv(path)
        logger.debug('file loaded')
        param = load_yaml('params.yaml')
        test_size = param ['data load']['test_size']

        train_data, test_data = train_test_split(df, test_size= test_size, random_state= 42)

        file_path = './data'

        save_data (train_data, test_data, file_path)
    
    except Exception as e:
        logger.error('error %s', e)
        raise

if __name__== '__main__':
    main()
