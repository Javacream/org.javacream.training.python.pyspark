from pyspark.sql import functions as F
from pyspark.sql.types import NumericType
import matplotlib.pyplot as plt

def show_and_save_plot(pandas_df, plottype:str, numeric_columns, volume_path):
    SUPPORTED_PLOT_TYPES = ['Histogram', 'Boxplot']
    if not plottype in SUPPORTED_PLOT_TYPES:
        raise ValueError(f'Ungültiger Plottyp: {plottype}, must be in {SUPPORTED_PLOT_TYPES}')
    for column in numeric_columns:
        values = pandas_df[column].dropna().astype(float)
        plt.figure(figsize=(8, 4))
        if plottype == 'Histogram':
            plt.hist(values, bins=20, edgecolor='black')
        elif plottype == 'Boxplot':
            plt.boxplot(values)
        plt.title(f'{plottype}: {column}')
        plt.xlabel(column)
        plt.ylabel('Häufigkeit')
        plt.tight_layout()
        plt.savefig(f'{volume_path}/{column}_histogram.png', dpi=150)
        plt.show()
        plt.close()

def determine_numeric_columns(databricks_df):
    numeric_columns = []
    for field in databricks_df.schema.fields:
        if isinstance(field.dataType, NumericType):
            numeric_columns.append(field.name)
    return numeric_columns
