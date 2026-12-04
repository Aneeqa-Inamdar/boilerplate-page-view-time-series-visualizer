
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Import data
df = pd.read_csv(
    'fcc-forum-pageviews.csv',
    parse_dates=['date'],
    index_col='date'
)

# Clean data by removing top and bottom 2.5%
df = df[
    (df['value'] >= df['value'].quantile(0.025)) &
    (df['value'] <= df['value'].quantile(0.975))
]


# Draw Line Plot
def draw_line_plot():
    df_line = df.copy()

    fig, ax = plt.subplots(figsize=(15, 5))

    ax.plot(df_line.index, df_line['value'], color='red')

    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')

    fig.savefig('line_plot.png')
    return fig


# Draw Bar Plot
def draw_bar_plot():
    df_bar = df.copy()

    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month

    df_bar = df_bar.groupby(
        ['year', 'month']
    )['value'].mean().unstack()

    fig = df_bar.plot(
        kind='bar',
        figsize=(10, 6)
    ).figure

    plt.xlabel('Years')
    plt.ylabel('Average Page Views')
    plt.legend(
        title='Months',
        labels=[
            'January', 'February', 'March', 'April',
            'May', 'June', 'July', 'August',
            'September', 'October', 'November', 'December'
        ]
    )

    fig.tight_layout()
    fig.savefig('bar_plot.png')
    return fig


# Draw Box Plot
def draw_box_plot():
    df_box = df.copy()

    # Prepare data for box plots
    df_box.reset_index(inplace=True)

    df_box['year'] = df_box['date'].dt.year
    df_box['month'] = df_box['date'].dt.strftime('%b')
    df_box['month_num'] = df_box['date'].dt.month

    # Sort months chronologically
    df_box = df_box.sort_values('month_num')

    # Create two adjacent box plots
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))

    sns.boxplot(
        x='year',
        y='value',
        data=df_box,
        ax=axes[0]
    )

    sns.boxplot(
        x='month',
        y='value',
        data=df_box,
        order=[
            'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
            'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'
        ],
        ax=axes[1]
    )

    # Set titles and labels
    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')

    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')

    fig.tight_layout()
    fig.savefig('box_plot.png')

    return fig
