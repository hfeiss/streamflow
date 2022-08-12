import get_data as g
import clean_data as c
import plot_history as p
import pandas as pd


def main(site_no, river_name, begin_date='Jan 1 2010', end_date='Jan 1 2022',
         clean_path=None, unit='cfs', limits=None, window=4):

    print(river_name)
    data = g.get_data(site_no, begin_date, end_date, clean_path)
    data = c.clean_data(data, clean_path)

    p.plot_history(data, river_name, unit, limits, window)


if __name__ == '__main__':

    site_no = '09328990'
    river_name = 'Cataract'
    clean_path = '../data/cataract.csv'
    unit = 'cfs'
    limits = (3000, 100000)
    main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # site_no = '07091200'
    # river_name = 'Arkansas'
    # clean_path = '../data/arkansas.csv'
    # unit = 'cfs'
    # limits = (300, 3500)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # site_no = '09251000'
    # river_name = 'Cross Mountian'
    # clean_path = '../data/cross_mountian.csv'
    # unit = 'cfs'
    # limits = (700, 5000)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # site_no = '06719505'
    # river_name = 'Clear Creek'
    # clean_path = '../data/clear_creek.csv'
    # unit = 'cfs'
    # limits = (200, 2000)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # site_no = '13290450'
    # river_name = 'Hells Canyon'
    # clean_path = '../data/dinoaur_yampa.csv'
    # unit = 'cfs'
    # limits = (7000, 80000)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # river_name = 'Yampa (Deerlodge > Echo)'
    # clean_path = '../data/dinoaur_yampa.csv'
    # unit = 'cfs'
    # limits = ()
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # site_no = '09234500'
    # river_name = 'Yampa (Deerlodge > Echo)'
    # clean_path = '../data/dinoaur_yampa.csv'
    # unit = 'cfs'
    # limits = (1100, 20000)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # site_no = '09260050'
    # river_name = 'Green (Lodore -> Echo)'
    # clean_path = '../data/dinosaur_green.csv'
    # unit = 'cfs'
    # limits = (1300, 25000)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # site_no = '09315000'
    # river_name = 'Desolation & Gray'
    # clean_path = '../data/desolation_gray.csv'
    # unit = 'cfs'
    # limits = (800, 10000)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # site_no = '09497500'
    # river_name = 'Salt'
    # clean_path = '../data/salt.csv'
    # unit = 'cfs'
    # limits = (800, 10000)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # site_no = '06077200'
    # river_name = 'Smith'
    # clean_path = '../data/smith.csv'
    # unit = 'cfs'
    # limits = (250, 1500)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # river_name = 'Royal Gorge'
    # data = pd.read_csv('../data/royal_gorge.csv')
    # data['datetime'] = pd.to_datetime(data['Date Time'].str[2:-1])
    # data = data[data['datetime'] > '1/1/2010']
    # print(data.head())
    # unit = 'cfs'
    # limits = (150, 7000)
    # p.plot_history(data, river_name, unit=unit, limits=limits)

    # site_no = '09058000'
    # river_name = 'Gore'
    # clean_path = '../data/gore.csv'
    # unit = 'cfs'
    # limits = (700, 2500)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # site_no = '09379500'
    # river_name = 'San Juan'
    # clean_path = '../data/san_juan.csv'
    # unit = 'cfs'
    # limits = (500, 8000)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # site_no = '09260050'
    # river_name = 'Yampa'
    # clean_path = '../data/yampa.csv'
    # unit = 'cfs'
    # limits = (1300, 25000)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # site_no = '14222500'
    # river_name = 'East Fork Lewis'
    # clean_path = '../data/east_fork_lewis.csv'
    # unit = 'cfs'
    # limits = (600, 2800)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # site_no = '09234500'
    # river_name = 'Gates of Lodore (Green)'
    # clean_path = '../data/green.csv'
    # unit = 'cfs'
    # limits = (1100, 20000)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # site_no = '13336500'
    # river_name = 'Selway'
    # clean_path = '../data/selway.feather'
    # unit = 'cfs'
    # limits = (700, 35000)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # site_no = '13317000'
    # river_name = 'Salmon (Main Fork)'
    # clean_path = '../data/salmon.csv'
    # unit = 'cfs'
    # limits = (2000, 30000)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # site_no = '14372300'
    # river_name = 'Rogue River'
    # clean_path = '../data/rogue.csv'
    # unit = 'cfs'
    # limits = (1200, 30000)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # site_no = '13309220'
    # river_name = 'Salmon (Middle Fork)'
    # clean_path = '../data/middle_fork_salmon.csv'
    # unit = 'cfs'
    # limits = (700, 10000)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # site_no = '13337000'
    # river_name = 'Lochsa'
    # clean_path = '../data/lochsa.csv'
    # unit = 'cfs'
    # limits = (1500, 25000)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # site_no = '13290450'
    # river_name = 'Hells Canyon'
    # clean_path = '../data/hells_canyon_snake.csv'
    # unit = 'cfs'
    # limits = (7000, 80000)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # site_no = '09163500'
    # river_name = 'Westwater (Colorado)'
    # clean_path = '../data/westwater.csv'
    # unit = 'cfs'
    # limits = (2000, 30000)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)

    # site_no = '14301500'
    # river_name = 'Jordan Creek'
    # clean_path = '../data/jordan.csv'
    # unit = 'ft'
    # limits = (6, 10)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)
    
    # site_no = '09404200'
    # river_name = 'The Grand Canyon'
    # clean_path = '../data/the_canyon.csv'
    # unit = 'cfs'
    # limits = (4, 1048000)
    # main(site_no, river_name, clean_path=clean_path, unit=unit, limits=limits)