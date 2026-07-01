from modules.import_data import import_data
from modules.cleaning import clean_data
from modules.quality_control import quality_control

df = import_data("Dummy_AMR_Data_Expanded_50.xlsx")

clean_df = clean_data(df)

qc_df = quality_control(clean_df)

print()

print(qc_df.head())