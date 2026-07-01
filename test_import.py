from modules.import_data import import_data

# Nama file Excel
file = "Dummy_AMR_Data_Expanded_50.xlsx"

# Membaca data
df = import_data(file)

# Menampilkan 5 data pertama
if df is not None:

    print()

    print(df.head())