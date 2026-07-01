from modules.import_data import import_data
from modules.cleaning import clean_data

# Membaca data
df = import_data("Dummy_AMR_Data_Expanded_50.xlsx")

# Membersihkan data
clean_df = clean_data(df)

print()
print(clean_df.head())