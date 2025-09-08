import streamlit as st
import requests
import pandas as pd

st.title("🌍 NASA POWER Historical Weather - Surabaya 2024")

# NASA POWER API endpoint
url = "https://power.larc.nasa.gov/api/temporal/daily/point"
params = {
    "parameters": "T2M,T2M_MAX,T2M_MIN,WS2M,RH2M",
    "start": "20240101",
    "end": "20241231",
    "latitude": -7.25,
    "longitude": 112.77,
    "format": "JSON",
    "community": "AG"
}

response = requests.get(url, params=params)

if response.status_code == 200:
    data = response.json()

    # Ambil bagian data harian
    daily_data = data["properties"]["parameter"]

    # Convert ke DataFrame
    df = pd.DataFrame(daily_data)
    df = df.T.reset_index()
    df.rename(columns={"index": "Tanggal"}, inplace=True)

    # Tampilkan tabel
    st.dataframe(df)

else:
    st.error("Gagal mengambil data dari NASA POWER API")
