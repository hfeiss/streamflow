import os
import pandas as pd
import numpy as np


def clean_columns(columns):

    #00060 is cfs
    #00065 is ft

    result = []
    # cfs_dup = 0
    # ft_dup = 0
    # for col in columns[::-1]:
    #     if str(col)[-5:] == '00060':
    #         result.append('cfs' + '_x'*cfs_dup)
    #         cfs_dup += 1
    #     elif str(col)[-5:] == '00065':
    #         result.append('ft' + '_x'*ft_dup)
    #         ft_dup += 1
    #     else:
    #         col = str(col).replace('00060', 'flow_cfs')
    #         col = col.replace('00065', 'stage_ft')
    #         result.append(col)

    for col in columns[::-1]:
        if str(col)[-5:] == '00060':
            result.append('cfs')
        elif str(col)[-5:] == '00065':
            result.append('ft')
        else:
            col = str(col).replace('00060', 'flow_cfs')
            col = col.replace('00065', 'stage_ft')
            result.append(col)

    # reverse reverse list to choose non-archived cfs first
    return result[::-1]


def clean_rows(df):
    
    bad = {'Ice': 0, 'Ssn': np.nan}
    if 'ft' in df.columns:
        df['ft'] = df['ft'].replace(bad).astype(float)
        df['ft'].interpolate(inplace=True)

    if 'cfs' in df.columns:
        df['cfs'] = df['cfs'].replace(bad).astype(float)
        df['cfs'].interpolate(inplace=True)

    return df


def clean_data(data, write_path=None):

    data.columns = clean_columns(data.columns)
    
    if list(data.columns).count('cfs') > 1:
        na_thresh = int(.5*len(data))
        data.dropna(thresh=na_thresh, axis=1, inplace=True)

    data = clean_rows(data)

    if write_path:
        _, file_type = os.path.splitext(write_path)
        if file_type == '.csv':
            data.to_csv(write_path, index=False)
        if file_type == '.feather':
            data.to_feather(write_path)

    return data


if __name__ == '__main__':

    data = pd.read_feather('../data/test.feather')
    cleaned_data = clean_data(data, '../data/test_cleaned.feather')