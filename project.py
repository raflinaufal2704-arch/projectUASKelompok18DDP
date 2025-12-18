import streamlit as st

#   INISIALISASI SESSION

if "keranjang" not in st.session_state:
    st.session_state["keranjang"] = []

if "total" not in st.session_state:
    st.session_state["total"] = 0


#   SIDEBAR MENU

st.sidebar.title(":green[🍽 Aplikasi Rumah Makan]")
halaman = st.sidebar.selectbox(
    "Pilih menu:",
    ["Halaman Utama", "Pilih Menu", "Keranjang & Total", "Cara Pembayaran"]
)

#   DATA MENU MAKANAN

menu_makanan = [
    {"nama": "Ayam Geprek", "harga": 15000, "gambar": "https://awsimages.detik.net.id/community/media/visual/2022/01/12/resep-ayam-geprek-jogja-1_43.jpeg?w=1200"},
    {"nama": "Nasi Goreng", "harga": 18000, "gambar": "https://awsimages.detik.net.id/community/media/visual/2023/10/08/resep-nasi-goreng-kecap-manis_43.jpeg?w=1200"},
    {"nama": "Ayam Bakar", "harga": 13000, "gambar": "https://media.istockphoto.com/id/1335661219/photo/tasty-ayam-bakar-hot-grilled-chicken-served-with-cucumber-lime-and-sauce-closeup-in-the-plate.jpg?s=612x612&w=0&k=20&c=RwlkI7LZQVrmceLQg929sOxXAYbfwYYFm0hkghonPW8="},
    {"nama": "Sambel Kentang Ati", "harga": 8000, "gambar": "https://www.shutterstock.com/image-photo/sambal-goreng-ati-kentang-pete-260nw-2418797861.jpg"},
    {"nama": "Ikan Bakar", "harga": 14000, "gambar": "https://media.istockphoto.com/id/1272602421/photo/delicious-grilled-tilapia-from-indonesia-with-rice-tempeh-vegetables-and-chilli-sauce-in-plate.jpg?s=612x612&w=0&k=20&c=IvA9Rq_fXu8D0HMBnf6vQ1wHRB9ATHILoNu3-bWEMAI="},
    {"nama": "Sambal Telur", "harga": 5000, "gambar": "https://www.shutterstock.com/image-photo/telur-balado-egg-typical-indonesian-260nw-2588061847.jpg"},
    {"nama": "Rendang", "harga": 20000, "gambar": "https://www.frisianflag.com/storage/app/media/uploaded-files/rendang-padang.jpg"}
]

#   DATA MENU MINUMAN

menu_minuman = [
    {"nama": "Es Teh", "harga": 6000, "gambar": "https://i.pinimg.com/474x/1b/9a/23/1b9a2382bc0fb55a1f8cea2c28e1be12.jpg"},
    {"nama": "Jus Jeruk", "harga": 7000, "gambar": "https://media.istockphoto.com/id/152971676/id/foto/segelas-jus-jeruk-dan-jeruk-segar.jpg?s=612x612&w=0&k=20&c=5uQp0Ip168dA34FZoP9O4uC83W6-V-yiTxZraqKL440="},
    {"nama": "Air Mineral", "harga": 4000, "gambar": "https://cdn.pixabay.com/photo/2017/02/28/08/50/water-2105213_1280.jpg"},
    {"nama": "Kopi", "harga": 8000, "gambar": "https://res.cloudinary.com/dk0z4ums3/image/upload/v1594099345/attached_image/ini-manfaat-konsumsi-kopi-hitam-dan-efek-sampingnya-untuk-kesehatan.jpg"},
    {"nama": "Susu", "harga": 11000, "gambar": "https://res.cloudinary.com/dk0z4ums3/image/upload/v1741852339/attached_image/7-susu-nabati-yang-lezat-dan-bernutrisi.jpg"},
    {"nama": "Jus Alpukat", "harga": 13000, "gambar": "https://png.pngtree.com/png-vector/20250603/ourmid/pngtree-avocado-juice-png-image_16454629.png"}
]

#   FUNGSI

def format_rupiah(angka):
    return f"Rp {angka:,}".replace(",", ".")

#   HALAMAN UTAMA

if halaman == "Halaman Utama":
    st.title(":blue[🍴 APLIKASI RUMAH MAKAN SEDERHANA]")
    st.subheader(":green[Kelompok 18]")
    st.write("---")

    st.header(":red[🍽 Menu Makanan]")
    for item in menu_makanan:
        col1, col2 = st.columns([1, 2])
        with col1:
            st.image(item["gambar"], width=150)
        with col2:
            st.subheader(item["nama"])
            st.write(format_rupiah(item["harga"]))
        st.write("---")

    st.header(":blue[🥤 Menu Minuman]")
    for item in menu_minuman:
        col1, col2 = st.columns([1, 2])
        with col1:
            st.image(item["gambar"], width=150)
        with col2:
            st.subheader(item["nama"])
            st.write(format_rupiah(item["harga"]))
        st.write("---")

#   HALAMAN PILIH MENU

elif halaman == "Pilih Menu":
    st.title(":red[🛒 Pilih Menu]")

    jenis = st.radio("Pilih jenis menu:", ["Makanan", "Minuman"])
    daftar_menu = menu_makanan if jenis == "Makanan" else menu_minuman

    nama_menu = st.selectbox("Pilih menu:", [m["nama"] for m in daftar_menu])

    for item in daftar_menu:
        if item["nama"] == nama_menu:
            harga = item["harga"]
            gambar = item["gambar"]

    st.image(gambar, width=250)
    st.write(f"Harga: {format_rupiah(harga)}")

    jumlah = st.number_input("Jumlah", min_value=1, step=1)

    if st.button(":green[➕ Tambah ke Keranjang]"):
        st.session_state["keranjang"].append({
            "nama": nama_menu,
            "jenis": jenis,
            "harga": harga,
            "jumlah": jumlah
        })
        st.success(f"{nama_menu} berhasil ditambahkan ke keranjang!")

#   HALAMAN KERANJANG & TOTAL

elif halaman == "Keranjang & Total":
    st.title(":blue[🧾 Keranjang Belanja]")

    if len(st.session_state["keranjang"]) == 0:
        st.warning("Keranjang masih kosong!")
    else:
        total = 0
        for i, item in enumerate(st.session_state["keranjang"]):
            subtotal = item["harga"] * item["jumlah"]
            total += subtotal

            col1, col2, col3 = st.columns([4, 2, 1])
            with col1:
                st.write(f"{item['nama']} ({item['jenis']}) x {item['jumlah']}")
            with col2:
                st.write(format_rupiah(subtotal))
            with col3:
                if st.button("❌", key=i):
                    st.session_state["keranjang"].pop(i)
                    st.rerun()

        st.write("---")
        st.subheader(f"💰 Total Bayar: {format_rupiah(total)}")
        st.session_state["total"] = total

#   HALAMAN PEMBAYARAN

elif halaman == "Cara Pembayaran":
    st.title(":orange[💳 Cara Pembayaran]")

    if st.session_state["total"] > 0:
        st.write(f"Total yang harus dibayar: {format_rupiah(st.session_state['total'])}")
        metode = st.selectbox("Pilih metode pembayaran:", ["Cash", "Transfer", "QRIS"])

        if st.button("Bayar"):
            st.success(f"Pembayaran berhasil menggunakan {metode}")
            st.session_state["keranjang"] = []
            st.session_state["total"] = 0
    else:
        st.warning("Belum ada pesanan!")
