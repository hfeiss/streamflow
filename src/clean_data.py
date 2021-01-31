import os
import pandas as pd
import numpy as np


def clean_columns(columns):

    #00060 is cfs
    #00065 is ft

    result = []
    for col in columns:
        if str(col)[-5:] == '00060':
            result.append('cfs')
        elif str(col)[-5:] == '00065':
            result.append('ft')
        else:
            col = str(col).replace('00060', 'flow_cfs')
            col = col.replace('00065', 'stage_ft')
            result.append(col)

    return result


def clean_rows(df):
    
    ice = {'Ice': 0}
    df['ft'] = df['ft'].replace(ice).astype(float)
    df['ft'].interpolate(inplace=True)
    df['cfs'] = df['cfs'].replace(ice).astype(float)
    df['cfs'].interpolate(inplace=True)

    return df


def clean_data(data, write_path=None):

    data.columns = clean_columns(data.columns)

    if write_path:
        _, file_type = os.path.splitext(write_path)
        if file_type == '.csv':
            data.to_csv(write_path, index=False)
        if file_type == '.feather':
            data.to_feather(write_path)

    return clean_rows(data)


if __name__ == '__main__':

    data = pd.read_feather('../data/test.feather')
    cleaned_data = clean_data(data, '../data/test_cleaned.feather')