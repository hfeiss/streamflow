import pandas as pd
import numpy as np
import statsmodels.api as sm
import matplotlib.pyplot as plt
from statsmodels.nonparametric.kernel_regression import KernelReg
from scipy.interpolate import make_interp_spline
from pandas.plotting import register_matplotlib_converters
from filepaths import Root
register_matplotlib_converters()
from matplotlib.ticker import ScalarFormatter
from matplotlib.ticker import MaxNLocator
from matplotlib.ticker import LogLocator
from matplotlib.ticker import MultipleLocator

# df['flow'] = df['flow'].rolling(14000, center=True).mean()

def get_cfs_ticks(lower, upper):

    if lower > upper:
        lower, upper = upper, lower

    result = []
    cfs = lower
    while cfs < upper:
        result.append(cfs)
        cfs *= 2

    return result

class unitError(Exception):
    pass


def smooth(y, window=5):
    return np.convolve(y, np.ones(window)/window)


def plot_history(df, river_name, unit='cfs', limits=None, window=4):

    if unit not in ['cfs', 'ft']:
        raise unitError('Must enter valid choice for unit [cfs, ft]')
    else:
        df = df[['datetime', unit]].copy()

    df.set_index(keys='datetime', drop=True, inplace=True)

    # generate summary stats
    average = pd.DataFrame(df.groupby([df.index.month, df.index.day]).describe())
    average.drop((2, 29), inplace=True, errors='ignore') # drop Feb 29 for leap years    

    # rename columns and prep for plotting
    cols = ['count', 'mean', 'std', 'min', '25%', '50%', '75%', 'max']
    average.columns = cols
    average.reset_index(drop=True, inplace=True)

    smoothed = pd.DataFrame()
    cols_to_smooth = ['mean', 'std', 'min', '25%', '50%', '75%', 'max']
    for col in cols_to_smooth:
        smoothed[col] = smooth(average[col], window)

    # make plot
    x = np.arange(len(smoothed))
    fig, ax = plt.subplots(1, 1, figsize=(12,8))
    fig.suptitle(river_name, fontsize=18)

    if unit == 'cfs':
        plt.yscale('log') # but keep linear if looking at ft

    if limits:
        # unpack limits and ensure correct order
        upper, lower = limits
        if lower > upper:
            lower, upper = upper, lower

        # basically np.where
        running = [True if flow >= lower and flow <= upper else False
                   for flow in smoothed['50%'].values]

        too_high = [True if flow > upper else False
                    for flow in smoothed['50%'].values]

        too_low = [True if flow < lower else False
                   for flow in smoothed['50%'].values]

        not_running = [not flow for flow in running]

    else:
        running = not_running = None

    # plot max
    ax.plot(x, smoothed['max'], label='Historical Max',
            color='tab:blue', linewidth=3)
    
    # plot min
    ax.plot(x, smoothed['min'], label='Historical Min',
            color='tab:orange', linewidth=3)
    
    # shade in IQR - green light
    # ax.fill_between(x, smoothed['25%'], smoothed['mean'] + smoothed['std'],
    ax.fill_between(x, smoothed['25%'], smoothed['75%'],
                    label='Usually Running', alpha=0.3, color='g',
                    where=running)

    # shade in IQR - red light
    # ax.fill_between(x, smoothed['25%'], smoothed['mean'] + smoothed['std'],
    # ax.fill_between(x, smoothed['25%'], smoothed['75%'],
    #                 label='Not Usually Running', alpha=0.3, color='r',
    #                 where=not_running)

    ax.fill_between(x, smoothed['25%'], smoothed['75%'],
                    label='Usually too low', alpha=0.3, color='r',
                    where=too_low)

    if any(too_high):
        ax.fill_between(x, smoothed['25%'], smoothed['75%'],
                        label='Usually too high', alpha=0.3, color='b',
                        where=too_high)

    # other options
    # ax.plot(x, average['mean'], linewidth=4, color='k')
    # ax.fill_between(x, average['mean'] - average['std'], average['mean'] + average['std'])
    # ax.plot(x, average['50%'])

    ax.set_xlim([window,365])

    x_ticks = np.linspace(15, 350, 12)
    ax.set_xticks(x_ticks)
    ax.set_xticklabels(['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                        'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])
    
    ax.tick_params(axis='x', length=0, labelsize=16) #which='both
    ax.tick_params(axis='y', length=6, labelsize=16, which='both')
    
    # ax.set_yticks(limits)
    ax.yaxis.set_major_formatter(ScalarFormatter())
    ax.ticklabel_format(style='plain', axis='y')

    y_ticks = range(lower, upper, lower)
    y_ticks = get_cfs_ticks(lower, upper)
    ax.set_yticks(y_ticks)

    ax.legend(fontsize=14)
    plt.tight_layout()

    river_name = river_name.replace(' ', '_')
    plt.savefig('../images/' + f'{river_name}.png', dpi=400)


if __name__ == "__main__":

    df = pd.read_feather('../data/selway.feather')
    plot_history(df, 'test', 'cfs', limits=(700, 35000))
