"""Penyimpanan antrean di luar memori server (Supabase lewat REST API).

Cuma pakai library bawaan Python (urllib, json). Kalau kunci Supabase belum
diisi di st.secrets, semua fungsi di sini tidak melakukan apa-apa dan
antrean tetap berjalan di memori seperti biasa.
"""
import json
import time
import urllib.request
from datetime import datetime

import streamlit as st
from logika import Pasien, PasienPrioritas, KATEGORI_PRIORITAS

JEDA_MUAT = 2        # detik, supaya server tidak terlalu sering membaca
_terakhir_muat = 0.0


def _kredensial():
    # mengambil alamat dan kunci dari st.secrets (None kalau belum diisi)
    try:
        return st.secrets["SUPABASE_URL"].rstrip("/"), st.secrets["SUPABASE_KEY"]
    except Exception:
        return None, None


def aktif():
    url, kunci = _kredensial()
    return url is not None


def _permintaan(metode, query="", isi=None):
    url, kunci = _kredensial()
    header = {
        "apikey": kunci,
        "Authorization": "Bearer " + kunci,
        "Content-Type": "application/json",
    }
    data = None
    if isi is not None:
        data = json.dumps(isi).encode("utf-8")
        header["Prefer"] = "resolution=merge-duplicates"
    req = urllib.request.Request(
        url + "/rest/v1/antrean_state" + query,
        data=data, headers=header, method=metode,
    )
    with urllib.request.urlopen(req, timeout=8) as r:
        teks = r.read().decode("utf-8")
    if teks:
        return json.loads(teks)
    return None


def ke_data(antrean):
    # ubah objek Antrean jadi data sederhana (list of dictionary) untuk disimpan
    daftar = []
    for p in antrean.daftar:
        daftar.append({
            "nomor": p.nomor, "nama": p.nama, "layanan": p.layanan,
            "kategori": p.kategori, "status": p.status,
            "waktu": p.waktu_daftar.isoformat(),
        })
    return {"counter": antrean.counter, "pasien": daftar}


def isi_dari_data(antrean, data):
    # kebalikan ke_data: bangun lagi objek Pasien dari data yang tersimpan
    daftar = []
    for d in data["pasien"]:
        if d["kategori"] in KATEGORI_PRIORITAS:
            p = PasienPrioritas(d["nomor"], d["nama"], d["layanan"], d["kategori"])
        else:
            p = Pasien(d["nomor"], d["nama"], d["layanan"], d["kategori"])
        p.status = d["status"]
        p.waktu_daftar = datetime.fromisoformat(d["waktu"])
        daftar.append(p)
    antrean.daftar = daftar
    antrean.counter = data["counter"]


def segarkan(antrean, paksa=False):
    # baca data terbaru dari penyimpanan ke objek antrean
    global _terakhir_muat
    if not aktif():
        return
    if not paksa and time.time() - _terakhir_muat < JEDA_MUAT:
        return
    try:
        hasil = _permintaan("GET", "?id=eq.1&select=data")
        if hasil:
            isi_dari_data(antrean, hasil[0]["data"])
        _terakhir_muat = time.time()
    except Exception:
        pass   # gagal membaca: pakai data terakhir yang ada di memori


def simpan(antrean):
    # tulis kondisi antrean sekarang ke penyimpanan
    global _terakhir_muat
    if not aktif():
        return
    try:
        _permintaan("POST", "", {"id": 1, "data": ke_data(antrean)})
        _terakhir_muat = time.time()
    except Exception:
        st.warning("Gagal menyimpan ke penyimpanan online.")