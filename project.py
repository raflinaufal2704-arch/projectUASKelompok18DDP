import streamlit as st

# ================================
#   SIDEBAR MENU
# ================================
st.sidebar.title("Pilih aplikasi")
halaman = st.sidebar.selectbox(
    "Pilih menu:",
    ["Halaman Utama", "Pilih Menu", "Total Pembayaran", "Cara Pembayaran"]
)

# ================================
#   DATA MENU MAKANAN
# ================================
menu_makanan = [
    {
        "nama": "Ayam Geprek",
        "harga": 15000,
        "gambar": "https://awsimages.detik.net.id/community/media/visual/2022/01/12/resep-ayam-geprek-jogja-1_43.jpeg?w=1200"
    },
    {
        "nama": "Nasi Goreng",
        "harga": 18000,
        "gambar": "https://awsimages.detik.net.id/community/media/visual/2023/10/08/resep-nasi-goreng-kecap-manis_43.jpeg?w=1200"
    },
    {
        "nama": "Ayam Bakar",
        "harga": 13000,
        "gambar": "https://media.istockphoto.com/id/1335661219/photo/tasty-ayam-bakar-hot-grilled-chicken-served-with-cucumber-lime-and-sauce-closeup-in-the-plate.jpg?s=612x612&w=0&k=20&c=RwlkI7LZQVrmceLQg929sOxXAYbfwYYFm0hkghonPW8="
    },
    {
        "nama": "Sambel Kentang Ati",
        "harga": 8000,
        "gambar":"https://www.shutterstock.com/image-photo/sambal-goreng-ati-kentang-pete-260nw-2418797861.jpg"
    },
    {
        "nama": "Ikan Bakar",
        "harga": 14000,
        "gambar":"https://media.istockphoto.com/id/1272602421/photo/delicious-grilled-tilapia-from-indonesia-with-rice-tempeh-vegetables-and-chilli-sauce-in-plate.jpg?s=612x612&w=0&k=20&c=IvA9Rq_fXu8D0HMBnf6vQ1wHRB9ATHILoNu3-bWEMAI="
    },
    {
        "nama": "Sambal Telur",
        "harga": 5000,
        "gambar":"https://www.shutterstock.com/image-photo/telur-balado-egg-typical-indonesian-260nw-2588061847.jpg"
    },
    {
        "nama": "Rendang",
        "harga":20000,
        "gambar":"https://www.frisianflag.com/storage/app/media/uploaded-files/rendang-padang.jpg"
    }
]
menu_minuman =[
    {
        "nama":"Es Teh",
        "harga":6000,
        "gambar":"https://i.pinimg.com/474x/1b/9a/23/1b9a2382bc0fb55a1f8cea2c28e1be12.jpg"
    },
{
        "nama":"Jus Jeruk",
        "harga":7000,
        "gambar":"https://media.istockphoto.com/id/152971676/id/foto/segelas-jus-jeruk-dan-jeruk-segar.jpg?s=612x612&w=0&k=20&c=5uQp0Ip168dA34FZoP9O4uC83W6-V-yiTxZraqKL440="
    },
{
        "nama":"Air Mineral",
        "harga":4000,
        "gambar":"https://cdn.pixabay.com/photo/2017/02/28/08/50/water-2105213_1280.jpg"
    },
{
        "nama":"Kopi",
        "harga":8000,
        "gambar":"https://res.cloudinary.com/dk0z4ums3/image/upload/v1594099345/attached_image/ini-manfaat-konsumsi-kopi-hitam-dan-efek-sampingnya-untuk-kesehatan.jpg"
    },
{
        "nama":"Susu",
        "harga":"11000",
        "gambar":"https://res.cloudinary.com/dk0z4ums3/image/upload/v1741852339/attached_image/7-susu-nabati-yang-lezat-dan-bernutrisi.jpg"
    },
{
        "nama":"Jus Alpukat",
        "harga":13000,
        "gambar":"https://png.pngtree.com/png-vector/20250603/ourmid/pngtree-avocado-juice-png-image_16454629.png"
    },

]

# ================================
#   HALAMAN UTAMA
# ================================
def format_rupiah(angka):
    return f"Rp {int(angka):,}".replace(",", ".")

if halaman == "Halaman Utama":
    st.title("APLIKASI RUMAH MAKAN SEDERHANA")
    st.subheader(":green[INI BUATAN KELOMPOK 18]")
    st.write("---")
    st.header(":red[MENU MAKANAN]")

    # Tampilkan setiap makanan dengan kartu
    for item in menu_makanan:
        col1, col2 = st.columns([1, 2])
        with col1:
            st.image(item["gambar"], width=180)
        with col2:
            st.subheader(item["nama"])
            st.write(f"{format_rupiah(item['harga'])}")


        st.write("---")
    st.header (":blue[MENU MINUMAN]")
    for item in menu_minuman:
        col1, col2 = st.columns([1, 2])
        with col1:
            st.image(item["gambar"], width=180)
        with col2:
            st.subheader(item["nama"])
            st.write(f"{format_rupiah(item['harga'])}")


        st.write("---")


# ================================
#   HALAMAN PILIH MENU
# ================================
elif halaman == "Pilih Menu":
    st.title(":orange[Pilih Menu Yang Anda Mau]")

    daftar_nama = [m["nama"] for m in menu_makanan]
    makanan = st.selectbox("Pilih makanan:", daftar_nama)

    # Ambil harga & gambar berdasarkan pilihan
    for item in menu_makanan:
        if item["nama"] == makanan:
            harga_makanan = item["harga"]
            gambar_makanan = item["gambar"]

    st.image(gambar_makanan, width=250)
    st.write(f"Harga: Rp {harga_makanan}")
    jumlah_makanan = st.number_input("Jumlah", min_value=0, key="jumlah_makanan")

    daftar_nama = [m["nama"] for m in menu_minuman]
    minuman = st.selectbox("Pilih minuman:", daftar_nama)

    for item in menu_minuman:
        if item["nama"] == minuman:
            harga_minuman = item["harga"]
            gambar_minuman = item["gambar"]

    st.image(gambar_minuman, width=250)
    st.write(f"Harga: Rp {harga_minuman}")

    jumlah_minuman = st.number_input("Jumlah", min_value=0, key="menu_minuman")
    total = (jumlah_makanan*harga_makanan)+(jumlah_minuman*harga_minuman)

    # Simpan ke session_state
    if st.button(":blue[Simpan Pesanan]"):
        st.session_state["menu"] = makanan,minuman
        st.session_state["jumlah_makan"] = jumlah_makanan 
        st.session_state["jumlah_minuman"]= jumlah_minuman 
        st.session_state["total"] = total
        st.success("Menu berhasil dipilih!")


# ================================
#   HALAMAN PEMESANAN
# ================================
elif halaman == "Total Pembayaran":
    st.title(":blue[Pesanan dan Total Harga]")

    if (
        "menu" in st.session_state
        and st.session_state["total"] > 0
    ):
        makanan, minuman = st.session_state["menu"]

        if st.session_state["jumlah_makan"] > 0:
            st.write(f"🍽️ Makanan : {makanan} x {st.session_state['jumlah_makan']}")

        if st.session_state["jumlah_minuman"] > 0:
            st.write(f"🥤 Minuman : {minuman} x {st.session_state['jumlah_minuman']}")

        st.write("---")
        st.subheader(f"💰 Total Harga: {format_rupiah(st.session_state['total'])}")

    else:
        st.warning("Pesanan masih kosong, silakan pilih menu terlebih dahulu!")



# ================================
#   HALAMAN TOTAL PEMBAYARAN
# ================================
elif halaman == "Cara Pembayaran":
    st.title(":red[Cara Pembayaran]")
    if "total" in st.session_state:
        st.write(f"Total yang harus dibayar: Rp {st.session_state['total']}")
        metode = st.selectbox("Pilih metode pembayaran:", ["Cash", "Transfer", "QRIS"])
        if st.button(":blue[Bayar]"):
            st.success(f"Pembayaran berhasil menggunakan: {metode}")
    else:
        st.warning("Belum ada pesanan!")