
import streamlit as st

st.set_page_config(
    page_title="JUST 20 SNACKS SHOP",
    page_icon="🍟",
    layout="wide"
)

# COLOUR THEME: DARK RED + ORANGE + CREAM

st.markdown("""
<style>
.stApp {
    background-color: #FFF4E5;
    color: #292929;
}

h1, h2, h3 {
    color: #7B1717 !important;
    font-weight: bold;
}

p, label, .stMarkdown {
    color: #292929;
}

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.shop-header {
    background: linear-gradient(135deg, #7B1717, #A52A2A);
    padding: 35px 20px;
    border-radius: 18px;
    text-align: center;
    margin-bottom: 25px;
}

.shop-header h1 {
    color: white !important;
    font-size: 42px;
}

.shop-header p {
    color: #FFF4E5;
    font-size: 17px;
}

.welcome {
    background-color: #FFE4CC;
    padding: 22px;
    border-radius: 15px;
    text-align: center;
    margin-bottom: 25px;
}

.food-card {
    background-color: white;
    border: 2px solid #F2C6A5;
    border-radius: 15px;
    padding: 18px;
    text-align: center;
    margin-bottom: 15px;
    min-height: 145px;
}

.food-card h3 {
    color: #7B1717 !important;
    font-size: 20px;
}

.food-card p {
    color: #555555;
}

div.stButton > button {
    background-color: #E84B32;
    color: white;
    border-radius: 10px;
    border: none;
    font-weight: bold;
    padding: 10px 20px;
}

div.stButton > button:hover {
    background-color: #7B1717;
    color: white;
}

[data-testid="stSidebar"] {
    background-color: #7B1717;
}

[data-testid="stSidebar"] * {
    color: white;
}

.stAlert {
    background-color: #FFE4CC;
    border-radius: 10px;
}

a {
    color: #E84B32 !important;
    font-weight: bold;
}

hr {
    border-color: #E84B32;
}

.footer {
    background-color: #7B1717;
    color: white;
    text-align: center;
    padding: 20px;
    border-radius: 12px;
}

.footer p {
    color: white;
}
</style>
""", unsafe_allow_html=True)


# SHOP HEADER

st.markdown("""
<div class="shop-header">
    <h1>🍟 JUST 20 SNACKS SHOP</h1>
    <p>DINE-IN • TAKEAWAYS • HALAL</p>
</div>
""", unsafe_allow_html=True)


# WELCOME

st.markdown("""
<div class="welcome">
    <h2>Welcome to JUST 20! ❤️</h2>
    <p>Your place for delicious snacks, tasty bites
    and refreshing drinks.</p>
    <p><b>Good Food • Great Taste • Happy Moments</b></p>
</div>
""", unsafe_allow_html=True)


# ABOUT US

st.header("🏪 About JUST 20")

st.write("""
JUST 20 SNACKS SHOP is a place where you can enjoy
delicious snacks and refreshing drinks.

We welcome customers for both dine-in and takeaway.

Visit us with your friends and family and enjoy your
favourite treats!
""")

st.divider()


# MENU

st.header("🍽️ Explore Our Menu")

category = st.selectbox(
    "Select Menu Category",
    [
        "All Items",
        "Snacks",
        "Burgers & Sandwiches",
        "Waffles & Pizza",
        "Drinks"
    ]
)


# MENU ITEMS

menu = {
    "Snacks": [
        "Chicken Loaded Fries",
        "Chicken Wings",
        "Chicken Popcorn",
        "Chicken Nuggets",
        "Chicken Cheese Balls",
        "French Fries"
    ],

    "Burgers & Sandwiches": [
        "Chicken Zinger Burger",
        "Chicken Burger",
        "Chicken Sandwich"
    ],

    "Waffles & Pizza": [
        "Triangle Waffles",
        "Pizza"
    ],

    "Drinks": [
        "Kulukki Sarbath",
        "Mojitos"
    ]
}


# DISPLAY MENU

def show_menu(items):
    columns = st.columns(3)

    for index, item in enumerate(items):
        with columns[index % 3]:
            st.markdown(f"""
            <div class="food-card">
                <h3>🍴 {item}</h3>
                <p>JUST 20 SPECIAL</p>
                <p><b>Price: To be updated</b></p>
            </div>
            """, unsafe_allow_html=True)


if category == "All Items":
    for section, items in menu.items():
        st.subheader(section)
        show_menu(items)

elif category == "Snacks":
    show_menu(menu["Snacks"])

elif category == "Burgers & Sandwiches":
    show_menu(menu["Burgers & Sandwiches"])

elif category == "Waffles & Pizza":
    show_menu(menu["Waffles & Pizza"])

elif category == "Drinks":
    show_menu(menu["Drinks"])


st.divider()


# WHY CHOOSE US

st.header("⭐ Why Visit JUST 20?")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 🍔")
    st.write("Tasty Snacks")

with col2:
    st.markdown("### 🥤")
    st.write("Refreshing Drinks")

with col3:
    st.markdown("### 🛍️")
    st.write("Dine-in & Takeaways")


st.divider()


# SHOP LOCATION

st.header("📍 Visit Our Shop")

st.write("""
**JUST 20 SNACKS SHOP**

No. 1, Parthasarathy Street,

Balavinayagar Nagar, Ayyavoo Colony,

Aminjikarai, Chennai,

Tamil Nadu – 600030.
""")

st.link_button(
    "📍 Find Us on Google Maps",
    "https://www.google.com/maps/search/?api=1&query=Just+20+Aminjikarai+Chennai"
)


st.divider()


# CONTACT

st.header("📞 Contact Us")

st.write("""
Want to visit JUST 20?

Come to our shop and enjoy your favourite snacks!
""")

st.info("Shop contact number will be added soon.")


# FOOTER

st.markdown("""
<div class="footer">
    <h3>🍟 JUST 20 SNACKS SHOP</h3>
    <p>DINE-IN • TAKEAWAYS • HALAL</p>
    <p>Thank you for visiting JUST 20! ❤️</p>
    <p>© 2026 JUST 20 SNACKS SHOP</p>
</div>
""", unsafe_allow_html=True)

