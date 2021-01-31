import os
import pandas as pd


def clean_date(date):

    date = pd.to_datetime(date)
    return date.strftime('%Y-%m-%d')


def get_data(site_no, begin_date='Jan 1 2010', end_date='Jan 1 2021', write_path=None):

    begin_date = clean_date(begin_date)
    end_date = clean_date(end_date)

    url = (f'https://nwis.waterdata.usgs.gov/usa/nwis/uv/?cb_00060=on&cb_00065=on&format=rdb&'
           f'site_no={site_no}&period=&begin_date={begin_date}&end_date={end_date}')

    print(f'Fetching data from:\n{url}\n')

    data = pd.read_csv(url, sep='\t', comment='#',
                       header=0, low_memory=False).drop(0).reset_index(drop=True)

    data['datetime'] = pd.to_datetime(data['datetime'])

    if write_path:
        _, file_type = os.path.splitext(write_path)
        if file_type == '.csv':
            data.to_csv(write_path, index=False)
        if file_type == '.feather':
            data.to_feather(write_path)

    return data


if __name__ == "__main__":

    site_no = 14222500
    begin_date = 'Jan 1 2010'
    end_date = '1-1-2021'

    data = get_data(site_no, begin_date, end_date,
                    '../data/test.feather')