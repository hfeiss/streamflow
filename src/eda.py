import pandas as pd
import numpy as np
import statsmodels.api as sm
import matplotlib.pyplot as plt
from statsmodels.nonparametric.kernel_regression import KernelReg
from scipy.interpolate import make_interp_spline
from pandas.plotting import register_matplotlib_converters
from filepaths import Root
register_matplotlib_converters()


paths = Root(__file__, depth=1).paths()
data = paths.data.path
images = paths.images.path

raw = pd.read_csv(data + 'clack.tsv', sep='\t', comment='#', header=1)
raw.dropna(subset=['14n'], inplace=True)

df = pd.DataFrame()
df['flow'] = raw['14n']
df['date_time'] = pd.to_datetime(raw['20d'])
# df['flow'] = df['flow'].rolling(14000, center=True).mean()
df.set_index(keys='date_time', drop=True, inplace=True)


def smooth(y, window=5):
    return np.convolve(y, np.ones(window)/window)


cols = ['count', 'mean', 'std', 'min', '25%', '50%', '75%', 'max']
average = pd.DataFrame(df.groupby([df.index.month, df.index.day]).describe())
average.columns = cols
average.drop((2, 29), inplace=True)
average.reset_index(drop=True, inplace=True)

window = 4
x_ticks = np.linspace(15, 350, 12)
fig, ax = plt.subplots(1, 1, figsize=(12,8))
x = np.arange(364 + window)
plt.yscale('log')
ax.plot(x, smooth(average['max'], window), color='k', label='Historical Max', linewidth=3)
ax.plot(x, smooth(average['min'], window), color='tab:orange', label='Historical Min', linewidth=4)
# ax.plot(x, average['mean'], linewidth=4, color='k')
ax.fill_between(x, smooth(average['25%'], window), smooth(average['mean'], window) + smooth(average['std'], window), label='Usual Range', alpha=0.3)
# ax.fill_between(x, average['mean'] - average['std'], average['mean'] + average['std'])
# ax.plot(x, average['50%'])
ax.set_xlim([window,365])
ax.set_xticks(x_ticks)
ax.set_xticklabels(['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])
ax.tick_params(axis='x', which='both', length=0, labelsize=20)
ax.legend(fontsize=20)
plt.tight_layout()
plt.savefig(images + 'working.png', dpi=400)


if __name__ == "__main__":
    print(df.head())
    print(average.head())
    print(average.shape)
    # print(average.loc[2, 29])
    # average.plot()
    # plt.show()
