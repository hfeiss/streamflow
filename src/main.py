import get_data as g
import clean_data as c
import plot_history as p
import pandas as pd


def main(site_no, river_name, begin_date='Jan 1 2010', end_date='Jan 1 2021',
         write_path=None, unit='cfs', limits=None, window=4):

    if write_path:
        clean_path = write_path.replace('.', '_cleaned.')
    else:
        clean_path = None

    data = g.get_data(site_no, begin_date, end_date, write_path)
    data = c.clean_data(data, clean_path)

    p.plot_history(data, river_name, unit, limits, window)


if __name__ == '__main__':

    site_no = 14222500
    river_name = 'East Fork Lewis'
    write_path = river_name
    unit = 'cfs'
    limits = (600, 2800)

    main(site_no, river_name, write_path=write_path, unit=unit, limits=limits)