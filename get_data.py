import MetaTrader5 as mt5
import pandas as pd

if not mt5.initialize():
    print("Gagal connect MT5")
    quit()

# Ambil 50 candle terakhir
symbol = "EURUSD"
rates = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_D1, 0, 50)
mt5.shutdown()

df = pd.DataFrame(rates)
df['time'] = pd.to_datetime(df['time'], unit='s')

# ==========================================
# FASE FEATURE ENGINEERING (TAMBAH INDIKATOR)
# ==========================================

# 1. Simple Moving Average (SMA) 5 dan 10 Hari
df['SMA_5'] = df['close'].rolling(window=5).mean()
df['SMA_10'] = df['close'].rolling(window=10).mean()

# 2. Persentase Perubahan Harga (Momentum harian)
df['Daily_Return'] = df['close'].pct_change()

# 3. Membersihkan Data (PENTING!)
# Karena SMA 10 butuh 10 hari, maka 9 baris pertama pasti kosong (NaN).
# AI tidak bisa membaca data kosong, jadi kita harus hapus baris yang ada NaN-nya.
df.dropna(inplace=True)

print("\n--- Data dengan Indikator Siap untuk AI ---")
# Tampilkan kolom-kolom penting saja biar terminal tidak penuh
print(df[['time', 'close', 'SMA_5', 'SMA_10', 'Daily_Return']])