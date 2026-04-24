import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import random

st.set_page_config(page_title="VLA - Virtual Laboratory Assistant", page_icon="🔊", layout="wide")

st.title("🔊 Virtual Laboratory Assistant (VLA)")
st.subheader("Materi: Efek Doppler dan Intensitas Gelombang")
st.markdown("---")

# ========== FUNGSI PERSUASI VERBAL ==========
kata_semangat = [
    "🌟 **Bagus sekali!** Kamu hebat!",
    "👍 **Tepat sekali!** Pertanyaan yang cerdas!",
    "🎉 **Wah, kamu cepat paham!** Semangat terus!",
    "💪 **Kamu pasti bisa!** Terus belajar ya!",
    "🧠 **Pintar!** Kamu berbakat di fisika!",
    "📚 **Nah, itu benar!** Kamu sudah paham konsepnya.",
    "✨ **Hebat!** Pertanyaanmu sangat bagus!",
    "🏆 **Kamu luar biasa!** Terus semangat belajarnya!",
    "🎯 **Tepat sasaran!** Jawabanmu sangat baik!",
    "⭐ **Kamu hebat!** Sudah paham efek Doppler!"
]

kata_selamat = [
    "🎉🎉🎉 **SELAMAT! JAWABANMU BENAR!** 🎉🎉🎉\n\n🌟 Kamu hebat! Lanjutkan belajar ya!",
    "🏆 **WOW! BENAR!** 🏆\n\n💪 Kamu pasti bisa jadi ahli fisika!",
    "✅ **BENAR SEKALI!** ✅\n\n📚 Kamu sudah paham konsepnya dengan baik!",
    "🎯 **JAWABANMU TEPAT!** 🎯\n\n⭐ Nilai sempurna untukmu!",
    "🌈 **SELAMAT! KAMU PINTAR!** 🌈\n\n🚀 Terus semangat belajarnya!"
]

def kasih_semangat():
    return random.choice(kata_semangat)

def kasih_selamat():
    return random.choice(kata_selamat)

# ========== DAFTAR SOAL (5 EFEK DOPPLER + 5 INTENSITAS) ==========
soal_list = [
    # EFEK DOPPLER (5 soal)
    {
        "soal": "📝 **SOAL 1 (Efek Doppler - Mendekat)**\n\nSebuah mobil ambulans bergerak dengan kecepatan **20 m/s** mendekati seseorang. Frekuensi sirine **500 Hz**. Cepat rambat bunyi **340 m/s**.\n\n**Berapa frekuensi yang didengar?** (dalam Hz, bulatkan 2 desimal)",
        "jawaban": 531.25,
        "pembahasan": "fp = fs × (v / (v - vs)) = 500 × (340 / (340 - 20)) = 500 × (340/320) = 500 × 1.0625 = 531.25 Hz"
    },
    {
        "soal": "📝 **SOAL 2 (Efek Doppler - Menjauh)**\n\nAmbulans yang sama (vs = 20 m/s, fs = 500 Hz, v = 340 m/s) sekarang **menjauhi** orang tersebut.\n\n**Berapa frekuensi yang didengar?** (dalam Hz, bulatkan 2 desimal)",
        "jawaban": 472.22,
        "pembahasan": "fp = fs × (v / (v + vs)) = 500 × (340 / (340 + 20)) = 500 × (340/360) = 500 × 0.9444 = 472.22 Hz"
    },
    {
        "soal": "📝 **SOAL 3 (Efek Doppler - Mendekat)**\n\nSebuah mobil bergerak dengan kecepatan **30 m/s** mendekati seseorang. Frekuensi klakson **600 Hz**. Cepat rambat bunyi **340 m/s**.\n\n**Berapa frekuensi yang didengar?** (dalam Hz, bulatkan 2 desimal)",
        "jawaban": 657.14,
        "pembahasan": "fp = fs × (v / (v - vs)) = 600 × (340 / (340 - 30)) = 600 × (340/310) = 600 × 1.0968 = 657.14 Hz"
    },
    {
        "soal": "📝 **SOAL 4 (Efek Doppler - Menjauh)**\n\nMobil yang sama (vs = 30 m/s, fs = 600 Hz, v = 340 m/s) sekarang **menjauhi** orang tersebut.\n\n**Berapa frekuensi yang didengar?** (dalam Hz, bulatkan 2 desimal)",
        "jawaban": 551.35,
        "pembahasan": "fp = fs × (v / (v + vs)) = 600 × (340 / (340 + 30)) = 600 × (340/370) = 600 × 0.9189 = 551.35 Hz"
    },
    {
        "soal": "📝 **SOAL 5 (Konsep Efek Doppler)**\n\nSaat sumber bunyi **mendekati** pendengar, frekuensi yang didengar menjadi...\n\n(Jawab: 'lebih tinggi' atau 'lebih rendah')",
        "jawaban": "lebih tinggi",
        "pembahasan": "Saat sumber mendekat, gelombang di depan sumber terkompresi (rapat) sehingga frekuensi yang didengar lebih tinggi dari frekuensi sumber."
    },
    # INTENSITAS GELOMBANG (5 soal) - TANPA CONTOH JAWABAN
    {
        "soal": "📝 **SOAL 6 (Intensitas Gelombang)**\n\nSebuah sumber bunyi memiliki daya **0.001 Watt**. Hitung intensitas bunyi pada jarak **10 meter**! (Gunakan π = 3,14)",
        "jawaban": 7.96e-8,
        "pembahasan": "I = P / (4πr²) = 0,001 / (4 × 3,14 × 10²) = 0,001 / (1256) = 7,96 × 10⁻⁸ W/m²"
    },
    {
        "soal": "📝 **SOAL 7 (Intensitas Gelombang)**\n\nSebuah sumber bunyi memiliki daya **0.002 Watt**. Hitung intensitas bunyi pada jarak **5 meter**! (Gunakan π = 3,14)",
        "jawaban": 6.37e-6,
        "pembahasan": "I = P / (4πr²) = 0,002 / (4 × 3,14 × 5²) = 0,002 / (314) = 6,37 × 10⁻⁶ W/m²"
    },
    {
        "soal": "📝 **SOAL 8 (Intensitas Gelombang)**\n\nSebuah sumber bunyi memiliki daya **0.0005 Watt**. Hitung intensitas bunyi pada jarak **20 meter**! (Gunakan π = 3,14)",
        "jawaban": 9.95e-8,
        "pembahasan": "I = P / (4πr²) = 0,0005 / (4 × 3,14 × 20²) = 0,0005 / (5024) = 9,95 × 10⁻⁸ W/m²"
    },
    {
        "soal": "📝 **SOAL 9 (Konsep Intensitas)**\n\nJika jarak dari sumber bunyi menjadi **2 kali lipat**, bagaimana perubahan intensitas bunyi?\n\n(Jawab: '1/4 kali' atau '4 kali' atau 'sama saja')",
        "jawaban": "1/4 kali",
        "pembahasan": "I = P/(4πr²). Jika r menjadi 2r, maka r² menjadi 4r², sehingga I menjadi 1/4 kali intensitas awal."
    },
    {
        "soal": "📝 **SOAL 10 (Konsep Intensitas)**\n\nJika jarak dari sumber bunyi menjadi **3 kali lipat**, bagaimana perubahan intensitas bunyi?\n\n(Jawab: '1/9 kali' atau '9 kali' atau 'sama saja')",
        "jawaban": "1/9 kali",
        "pembahasan": "I = P/(4πr²). Jika r menjadi 3r, maka r² menjadi 9r², sehingga I menjadi 1/9 kali intensitas awal."
    }
]

# ========== CONTOH SOAL UNTUK BELAJAR ==========
contoh_soal_list = [
    """
📚 **CONTOH SOAL 1: Efek Doppler (Mendekat)**

**Soal:**
Sebuah mobil ambulans bergerak dengan kecepatan 25 m/s mendekati seseorang yang diam. Frekuensi sirine 600 Hz. Cepat rambat bunyi di udara 340 m/s. Berapa frekuensi yang didengar?

**Penyelesaian:**

Diketahui:
- fs = 600 Hz
- v = 340 m/s
- vs = 25 m/s (mendekat → pakai tanda MINUS)

Rumus: fp = fs × (v / (v - vs))

fp = 600 × (340 / (340 - 25))
fp = 600 × (340 / 315)
fp = 600 × 1,079
fp = 647,6 Hz

**Jawaban:** 647,6 Hz

💡 **Tips:** Semakin cepat sumber mendekat, semakin tinggi frekuensi yang didengar!
""",
    """
📚 **CONTOH SOAL 2: Efek Doppler (Menjauh)**

**Soal:**
Ambulans yang sama (vs = 25 m/s, fs = 600 Hz, v = 340 m/s) sekarang menjauhi orang tersebut. Berapa frekuensi yang didengar?

**Penyelesaian:**

Diketahui:
- fs = 600 Hz
- v = 340 m/s
- vs = 25 m/s (menjauh → pakai tanda PLUS)

Rumus: fp = fs × (v / (v + vs))

fp = 600 × (340 / (340 + 25))
fp = 600 × (340 / 365)
fp = 600 × 0,9315
fp = 558,9 Hz

**Jawaban:** 558,9 Hz

💡 **Tips:** Saat sumber menjauh, frekuensi yang didengar lebih rendah dari frekuensi sumber!
""",
    """
📚 **CONTOH SOAL 3: Intensitas Gelombang**

**Soal:**
Sebuah sumber bunyi memiliki daya 0,002 Watt. Hitung intensitas bunyi pada jarak 5 meter! (Gunakan π = 3,14)

**Penyelesaian:**

Diketahui:
- P = 0,002 Watt
- r = 5 meter
- π = 3,14

Rumus: I = P / (4πr²)

I = 0,002 / (4 × 3,14 × 5²)
I = 0,002 / (4 × 3,14 × 25)
I = 0,002 / (314)
I = 0,00000637
I = 6,37 × 10⁻⁶ W/m²

**Jawaban:** 6,37 × 10⁻⁶ W/m²

💡 **Tips:** Intensitas berbanding terbalik dengan kuadrat jarak (I ∝ 1/r²)!
""",
    """
📚 **CONTOH SOAL 4: Taraf Intensitas**

**Soal:** 
Intensitas bunyi suatu mesin adalah 10⁻⁶ W/m². Berapa taraf intensitasnya? (I₀ = 10⁻¹² W/m²)

**Penyelesaian:**

Diketahui:
- I = 10⁻⁶ W/m²
- I₀ = 10⁻¹² W/m²

Rumus: TI = 10 log (I / I₀)

TI = 10 log (10⁻⁶ / 10⁻¹²)
TI = 10 log (10⁶)
TI = 10 × 6
TI = 60 dB

**Jawaban:** 60 dB

💡 **Tips:** Taraf intensitas 60 dB setara dengan percakapan biasa!
""",
    """
📚 **CONTOH SOAL 5: Perbandingan Intensitas**

**Soal:**
Jika jarak dari sumber bunyi diperjauh menjadi 3 kali lipat dari jarak semula, bagaimana perubahan intensitas bunyi?

**Penyelesaian:**

Rumus: I = P / (4πr²)

Misalkan jarak awal = r, jarak baru = 3r

I₁ = P / (4πr²)
I₂ = P / (4π(3r)²) = P / (4π × 9r²) = I₁ / 9

**Jawaban:** Intensitas menjadi 1/9 kali dari intensitas awal

💡 **Tips:** Jika jarak n kali lipat, intensitas menjadi 1/n² kali!
"""
]

# ========== PENGATURAN TEMA ==========
def set_theme(theme_name):
    themes = {
        "Gelap (Dark)": ("#0E1117", "#FAFAFA", "#262730"),
        "Terang (Light)": ("#FFFFFF", "#262730", "#F0F2F6"),
        "Biru (Professional)": ("#0A1929", "#E3F2FD", "#1E3A5F"),
        "Hijau (Natural)": ("#0B2B1A", "#D4F4E6", "#1D4A2A"),
        "Ungu (Kreatif)": ("#1A0B2B", "#E6D4F4", "#3D1A6E")
    }
    bg, text, bg2 = themes.get(theme_name, themes["Gelap (Dark)"])
    st.markdown(f"""
    <style>
    .stApp {{ background-color: {bg}; color: {text}; }}
    .stMarkdown, .stMarkdown p, .stMarkdown h1, .stMarkdown h2, .stMarkdown h3 {{ color: {text} !important; }}
    </style>
    """, unsafe_allow_html=True)

if "theme" not in st.session_state:
    st.session_state.theme = "Gelap (Dark)"
set_theme(st.session_state.theme)

# ========== INISIALISASI ==========
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": f"Halo! Saya VLA, asisten lab virtualmu. 🎓\n\n{kasih_semangat()}\n\n**Ada 2 simulasi di sidebar:**\n1️⃣ Efek Doppler\n2️⃣ Intensitas Gelombang\n\n📚 **Mau belajar?** Ketik: **'contoh soal'**\n📝 **Mau latihan?** Ketik: **'minta soal'**\n\n💡 **Tips:** Geser slider di sidebar!"}
    ]

if "simulasi" not in st.session_state:
    st.session_state.simulasi = "Efek Doppler"
if "soal_aktif" not in st.session_state:
    st.session_state.soal_aktif = None
if "jawaban_benar" not in st.session_state:
    st.session_state.jawaban_benar = None
if "pembahasan" not in st.session_state:
    st.session_state.pembahasan = None

# Simpan nilai slider sebelumnya
if "last_vs" not in st.session_state:
    st.session_state.last_vs = 30
if "last_v" not in st.session_state:
    st.session_state.last_v = 340
if "last_fs" not in st.session_state:
    st.session_state.last_fs = 500
if "last_P" not in st.session_state:
    st.session_state.last_P = 0.001
if "last_r" not in st.session_state:
    st.session_state.last_r = 10

# ========== SIDEBAR ==========
with st.sidebar:
    st.header("⚙️ Pengaturan")
    
    st.subheader("🎨 Tema")
    tema_options = ["Gelap (Dark)", "Terang (Light)", "Biru (Professional)", "Hijau (Natural)", "Ungu (Kreatif)"]
    selected_theme = st.selectbox("Pilih tema:", tema_options, index=tema_options.index(st.session_state.theme))
    if selected_theme != st.session_state.theme:
        st.session_state.theme = selected_theme
        set_theme(selected_theme)
        st.rerun()
    
    st.markdown("---")
    
    st.subheader("📊 Pilih Simulasi")
    simulasi_pilihan = st.radio(
        "Pilih simulasi:",
        ["🔊 Efek Doppler", "📢 Intensitas Gelombang"],
        index=0 if st.session_state.simulasi == "Efek Doppler" else 1
    )
    
    if simulasi_pilihan == "🔊 Efek Doppler":
        st.session_state.simulasi = "Efek Doppler"
        st.markdown("---")
        st.header("🔊 Simulasi Efek Doppler")
        
        vs = st.slider("⚡ Kecepatan sumber (vs) [m/s]", 0, 100, 30)
        v = st.slider("🌬️ Cepat rambat bunyi (v) [m/s]", 300, 360, 340)
        fs = st.slider("🎵 Frekuensi sumber (fs) [Hz]", 200, 1000, 500)
        
        if vs < v:
            fp_pendekat = fs * (v / (v - vs))
            fp_menjauh = fs * (v / (v + vs))
            supersonik = False
        else:
            fp_pendekat = float('inf')
            fp_menjauh = fs * (v / (v + vs))
            supersonik = True
        
        # Respon perubahan slider
        if vs != st.session_state.last_vs:
            if vs > st.session_state.last_vs:
                st.session_state.messages.append({"role": "assistant", "content": f"🏃 **Kamu menaikkan kecepatan sumber menjadi {vs} m/s!**\n\nSemakin cepat sumber bergerak, gelombang di depan semakin rapat → frekuensi yang didengar **semakin tinggi**!\n\n{kasih_semangat()}"})
            else:
                st.session_state.messages.append({"role": "assistant", "content": f"🐢 **Kamu menurunkan kecepatan sumber menjadi {vs} m/s!**\n\nPerubahan frekuensi menjadi **lebih kecil**. Jika vs = 0, frekuensi = frekuensi sumber.\n\n{kasih_semangat()}"})
            st.session_state.last_vs = vs
        
        if v != st.session_state.last_v:
            st.session_state.messages.append({"role": "assistant", "content": f"🌡️ **Cepat rambat bunyi berubah menjadi {v} m/s!**\n\nCepat rambat bunyi dipengaruhi suhu udara. Semakin panas, bunyi semakin cepat.\n\n{kasih_semangat()}"})
            st.session_state.last_v = v
        
        if fs != st.session_state.last_fs:
            if fs > st.session_state.last_fs:
                st.session_state.messages.append({"role": "assistant", "content": f"🎵 **Frekuensi sumber naik menjadi {fs} Hz!**\n\nIni berarti bunyi asli menjadi **lebih tinggi** nadanya.\n\n{kasih_semangat()}"})
            else:
                st.session_state.messages.append({"role": "assistant", "content": f"🎵 **Frekuensi sumber turun menjadi {fs} Hz!**\n\nIni berarti bunyi asli menjadi **lebih rendah** nadanya.\n\n{kasih_semangat()}"})
            st.session_state.last_fs = fs
        
        col1, col2 = st.columns(2)
        with col1:
            if supersonik:
                st.metric("Frekuensi Mendekat", "~ (Supersonik!)")
            else:
                st.metric("Frekuensi Mendekat", f"{fp_pendekat:.1f} Hz")
        with col2:
            st.metric("Frekuensi Menjauh", f"{fp_menjauh:.1f} Hz")
        
        fig, ax = plt.subplots(figsize=(8, 4))
        labels = ['Sumber', 'Mendekat', 'Menjauh']
        freqs = [fs, fp_pendekat if fp_pendekat != float('inf') else 1000, fp_menjauh]
        ax.bar(labels, freqs, color=['blue', 'green', 'red'])
        ax.set_ylabel('Frekuensi (Hz)')
        ax.set_title('Perbandingan Frekuensi Efek Doppler')
        st.pyplot(fig)
        st.caption("📐 Rumus: fp = fs × (v / (v ± vs))")
        
    else:
        st.session_state.simulasi = "Intensitas Gelombang"
        st.markdown("---")
        st.header("📢 Simulasi Intensitas Gelombang")
        
        P = st.slider("💡 Daya sumber (P) [Watt]", 0.0001, 0.01, 0.001, format="%.4f")
        r = st.slider("📏 Jarak dari sumber (r) [meter]", 1, 50, 10)
        
        I = P / (4 * 3.14159 * r**2)
        I0 = 1e-12
        TI = 10 * np.log10(I / I0) if I > 0 else 0
        
        # Respon perubahan slider
        if P != st.session_state.last_P:
            st.session_state.messages.append({"role": "assistant", "content": f"💡 **Daya sumber berubah menjadi {P:.4f} Watt!**\n\nSemakin besar daya, semakin besar intensitas bunyi.\n\n{kasih_semangat()}"})
            st.session_state.last_P = P
        
        if r != st.session_state.last_r:
            if r > st.session_state.last_r:
                st.session_state.messages.append({"role": "assistant", "content": f"📏 **Jarak diperjauh menjadi {r} meter!**\n\nIntensitas bunyi **mengecil** karena I = P/(4πr²). Semakin jauh jarak, semakin kecil intensitasnya.\n\n{kasih_semangat()}"})
            else:
                st.session_state.messages.append({"role": "assistant", "content": f"📏 **Jarak didekatkan menjadi {r} meter!**\n\nIntensitas bunyi **membesar** karena lebih dekat ke sumber.\n\n{kasih_semangat()}"})
            st.session_state.last_r = r
        
        st.metric("Intensitas Bunyi (I)", f"{I:.2e} W/m²")
        st.metric("Taraf Intensitas (TI)", f"{TI:.1f} dB")
        
        jarak_range = np.arange(1, 51, 1)
        intensitas_range = P / (4 * 3.14159 * jarak_range**2)
        
        fig2, ax2 = plt.subplots(figsize=(8, 4))
        ax2.plot(jarak_range, intensitas_range, 'b-', linewidth=2)
        ax2.axvline(x=r, color='red', linestyle='--', label=f'Jarak = {r} m')
        ax2.axhline(y=I, color='green', linestyle='--', label=f'I = {I:.2e} W/m²')
        ax2.set_xlabel('Jarak (m)')
        ax2.set_ylabel('Intensitas (W/m²)')
        ax2.set_title('Hubungan Jarak dengan Intensitas Bunyi')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        st.pyplot(fig2)
        st.caption("📐 Rumus: I = P / (4πr²) | TI = 10 log(I/I₀) dB")

# ========== FUNGSI MENJAWAB PERTANYAAN ==========
def jawab_pertanyaan(prompt):
    p = prompt.lower()
    
    # ===== CONTOH SOAL (untuk belajar) =====
    if any(kata in p for kata in ["contoh soal", "contoh", "pembahasan", "cara mengerjakan"]):
        return random.choice(contoh_soal_list) + "\n\n💡 **Mau latihan sendiri?** Ketik: **'minta soal'**"
    
    # ===== MINTA SOAL (latihan tanpa jawaban) =====
    if any(kata in p for kata in ["minta soal", "soal", "latihan", "quiz"]):
        pilih_soal = random.choice(soal_list)
        st.session_state.soal_aktif = pilih_soal["soal"]
        st.session_state.jawaban_benar = pilih_soal["jawaban"]
        st.session_state.pembahasan = pilih_soal["pembahasan"]
        return pilih_soal["soal"]
    
    # ===== MENCOCOKAN JAWABAN =====
    if st.session_state.jawaban_benar is not None:
        try:
            # Coba konversi ke float
            jawaban_user_float = float(prompt.replace(",", ".").split()[-1])
            jawaban_benar_float = float(st.session_state.jawaban_benar) if isinstance(st.session_state.jawaban_benar, (int, float)) else None
            
            if jawaban_benar_float is not None and abs(jawaban_user_float - jawaban_benar_float) < 0.5:
                # JAWABAN BENAR
                st.session_state.soal_aktif = None
                st.session_state.jawaban_benar = None
                return f"{kasih_selamat()}\n\n✅ **Jawabanmu: {jawaban_user_float}**\n\n📚 **Pembahasan:** {st.session_state.pembahasan}\n\n🎉 Luar biasa! Mau coba soal lain? Ketik **'minta soal'**"
            else:
                # JAWABAN SALAH
                return f"🙏 {kasih_semangat()}\n\n❌ **Jawabanmu: {jawaban_user_float}** masih belum tepat.\n\n📚 **Jawaban yang benar adalah: {st.session_state.jawaban_benar}**\n\n📝 **Pembahasan:** {st.session_state.pembahasan}\n\n💪 **Jangan menyerah!** Coba soal lain dengan ketik **'minta soal'**"
        except:
            # Jawaban dalam bentuk teks
            if str(st.session_state.jawaban_benar).lower() in prompt.lower():
                # JAWABAN BENAR
                st.session_state.soal_aktif = None
                st.session_state.jawaban_benar = None
                return f"{kasih_selamat()}\n\n✅ **Jawabanmu benar!**\n\n📚 **Pembahasan:** {st.session_state.pembahasan}\n\n🎉 Mau coba soal lain? Ketik **'minta soal'**"
            else:
                # JAWABAN SALAH
                return f"🙏 {kasih_semangat()}\n\n❌ **Jawabanmu: '{prompt}'** masih belum tepat.\n\n📚 **Jawaban yang benar adalah: {st.session_state.jawaban_benar}**\n\n📝 **Pembahasan:** {st.session_state.pembahasan}\n\n💪 Coba lagi dengan ketik **'minta soal'**"
    
    # ===== BASA-BASI =====
    if any(kata in p for kata in ["halo", "hai", "hello", "hi", "assalamualaikum"]):
        return f"**Halo juga!** 👋\n\n{kasih_semangat()}\n\n📚 **Belajar:** Ketik 'contoh soal'\n📝 **Latihan:** Ketik 'minta soal'\n\n💡 Geser slider di sidebar untuk simulasi!"
    
    if any(kata in p for kata in ["apa kabar", "how are you"]):
        return f"**Kabar baik!** 😊\n\n{kasih_semangat()}\n\n📚 **Mau belajar atau latihan?**\n- 'contoh soal' → lihat pembahasan\n- 'minta soal' → coba jawab sendiri"
    
    if any(kata in p for kata in ["terima kasih", "makasih", "thanks"]):
        return f"**Sama-sama!** 🙏\n\n{kasih_semangat()}\n\nAda yang ingin kamu tanyakan lagi? Coba ketik **'contoh soal'** atau **'minta soal'**"
    
    # ===== PENJELASAN MATERI =====
    if any(kata in p for kata in ["intensitas", "taraf intensitas", "desibel", "db"]):
        return f"""🔊 **Intensitas Gelombang Bunyi**\n\n{kasih_semangat()}\n\n**Rumus:**\n- I = P / (4πr²)\n- TI = 10 log(I/I₀) dB\n\n**Semakin jauh jarak, intensitas semakin kecil!**\n\n📚 **Belajar:** Ketik 'contoh soal'\n📝 **Latihan:** Ketik 'minta soal'"""
    
    if any(kata in p for kata in ["efek doppler", "doppler"]):
        return f"""🔊 **Efek Doppler**\n\n{kasih_semangat()}\n\n**Rumus:** fp = fs × (v / (v ± vs))\n\n**Aturan:**\n- Sumber mendekat → frekuensi LEBIH TINGGI\n- Sumber menjauh → frekuensi LEBIH RENDAH\n\n📚 **Belajar:** Ketik 'contoh soal'\n📝 **Latihan:** Ketik 'minta soal'"""
    
    # ===== JAWABAN DEFAULT =====
    return f"""{kasih_semangat()} 💡

**Yang bisa kamu lakukan:**

📚 **BELAJAR (lihat contoh + pembahasan):**
> Ketik **'contoh soal'**

📝 **LATIHAN (coba jawab sendiri):**
> Ketik **'minta soal'**
> - Ada 10 soal (5 Efek Doppler + 5 Intensitas)
> - Jika salah, saya kasih tahu jawaban benar + pembahasan

🎛️ **SIMULASI di sidebar:**
> Geser slider, saya jelaskan perubahannya

🎨 **Ganti tema di sidebar!**

**Coba sekarang: ketik 'contoh soal' atau 'minta soal'** 🚀"""


# ========== AREA CHAT ==========
col1, col2 = st.columns([2, 1])

with col1:
    st.header("💬 Chat dengan VLA")
    
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    if prompt := st.chat_input("Ketik pertanyaanmu di sini..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        with st.chat_message("assistant"):
            with st.spinner("VLA sedang berpikir..."):
                ai_response = jawab_pertanyaan(prompt)
                st.markdown(ai_response)
                st.session_state.messages.append({"role": "assistant", "content": ai_response})

with col2:
    st.header("📚 Ringkasan Materi")
    st.markdown("""
    ### 🔊 **EFEK DOPPLER**
    
    **Definisi:**
    > Perubahan frekuensi bunyi yang didengar akibat gerak relatif antara sumber bunyi dan pendengar.
    
    **Rumus:**
fp = fs × (v / (v ± vs))


**Keterangan:**
| Simbol | Arti | Satuan |
|--------|------|--------|
| fp | Frekuensi pendengar | Hz |
| fs | Frekuensi sumber | Hz |
| v | Cepat rambat bunyi | m/s |
| vs | Kecepatan sumber | m/s |

**Aturan Tanda ±:**
- **MINUS (-)** : Sumber **mendekati** pendengar → fp > fs (nada lebih tinggi)
- **PLUS (+)** : Sumber **menjauhi** pendengar → fp < fs (nada lebih rendah)

**Contoh sehari-hari:**
- Sirine ambulans yang berubah nadanya saat lewat
- Suara kereta api saat melintas di stasiun
- Mobil balap F1 yang melewati penonton

---

### 📢 **INTENSITAS GELOMBANG**

**Definisi:**
> Besar energi bunyi yang dipindahkan per satuan luas per satuan waktu. Semakin besar intensitas, semakin keras bunyi yang terdengar.

**Rumus Intensitas:**
I = P / (4πr²)


**Keterangan:**
| Simbol | Arti | Satuan |
|--------|------|--------|
| I | Intensitas bunyi | W/m² |
| P | Daya sumber bunyi | Watt |
| r | Jarak dari sumber | meter |

**Taraf Intensitas (TI):**
TI = 10 log (I / I₀) dB

- I₀ = 10⁻¹² W/m² (ambang pendengaran manusia)

**Contoh Taraf Intensitas:**
| Sumber Bunyi | TI (dB) |
|--------------|---------|
| Ambang dengar | 0 dB |
| Bisik-bisik | 20 dB |
| Percakapan biasa | 60 dB |
| Suara motor | 80 dB |
| Konser rock | 110 dB |
| Ambang sakit | 120 dB |

**Hubungan Jarak dan Intensitas:**
> I ∝ 1/r² → Jika jarak 2x lipat, intensitas menjadi 1/4 kali

---

### 💡 **Tips Belajar:**
1. 📚 **Ketik 'contoh soal'** → lihat soal + pembahasan
2. 📝 **Ketik 'minta soal'** → latihan menjawab soal
3. 🎛️ **Geser slider simulasi** di sidebar
4. 🎨 **Ganti tema** di sidebar
""")

st.success(f"✅ **Simulasi aktif: {st.session_state.simulasi}**\n\n📚 Ketik 'contoh soal' untuk belajar\n📝 Ketik 'minta soal' untuk latihan")

st.markdown("---")
st.caption("© VLA - Virtual Laboratory Assistant | Skripsi Pendidikan Fisika")