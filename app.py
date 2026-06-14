import streamlit as st
import pandas as pd
import random

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="MallQ",
    page_icon="🛍️",
    layout="wide"
)

# -----------------------------
# CUSTOM CSS
# -----------------------------
st.markdown("""
<style>

.main {
    background-color: #f7f8fc;
}

.hero {
    background: linear-gradient(135deg,#6C63FF,#FF6584);
    padding: 25px;
    border-radius: 20px;
    color: white;
    text-align: center;
}

.stButton>button {
    background-color: #6C63FF;
    color: white;
    border-radius: 10px;
    border: none;
}

.card {
    background: white;
    padding: 15px;
    border-radius: 15px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# SAMPLE PRODUCT DATA
# -----------------------------
products = pd.DataFrame({
    "Product":[
        "Nike Air Max",
        "Adidas Ultraboost",
        "iPhone 16",
        "Samsung S25",
        "Levis Jeans",
        "Zara Jacket",
        "Boat Headphones",
        "Puma Sneakers"
    ],

    "Store":[
        "Nike",
        "Adidas",
        "Apple",
        "Samsung",
        "Levis",
        "Zara",
        "Croma",
        "Puma"
    ],

    "Price":[
        8999,
        9999,
        79999,
        74999,
        2999,
        4999,
        1999,
        3999
    ],

    "Offer":[
        "10% OFF",
        "15% OFF",
        "Free AirPods",
        "₹3000 Cashback",
        "20% OFF",
        "Buy 2 Get 1",
        "30% OFF",
        "15% OFF"
    ],

    "Floor":[
        "Ground Floor",
        "Ground Floor",
        "First Floor",
        "First Floor",
        "Second Floor",
        "Second Floor",
        "Third Floor",
        "Ground Floor"
    ]
})

# -----------------------------
# SESSION STATES
# -----------------------------
if "page" not in st.session_state:
    st.session_state.page = "login"

if "wishlist" not in st.session_state:
    st.session_state.wishlist = []

if "cart" not in st.session_state:
    st.session_state.cart = []

# -----------------------------
# LOGIN PAGE
# -----------------------------
if st.session_state.page == "login":

    st.markdown("""
    <div class="hero">
        <h1>🛍️ MallQ</h1>
        <h3>Shop Smarter. Compare Faster.</h3>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.subheader("📱 Login")

    phone = st.text_input(
        "Enter Phone Number",
        max_chars=10
    )

    if st.button("Send OTP"):

        st.session_state.otp = "1234"
        st.session_state.page = "otp"
        st.rerun()

# -----------------------------
# OTP PAGE
# -----------------------------
elif st.session_state.page == "otp":

    st.title("🔐 OTP Verification")

    st.info("Demo OTP: 1234")

    entered = st.text_input("Enter OTP")

    if st.button("Verify OTP"):

        if entered == "1234":

            st.session_state.page = "profile"
            st.rerun()

        else:
            st.error("Incorrect OTP")

# -----------------------------
# PROFILE PAGE
# -----------------------------
elif st.session_state.page == "profile":

    st.title("👤 Complete Your Profile")

    name = st.text_input("Full Name")
    email = st.text_input("Email Address")

    if st.button("Continue"):

        st.session_state.name = name
        st.session_state.email = email
        st.session_state.page = "dashboard"

        st.rerun()

# -----------------------------
# DASHBOARD
# -----------------------------
elif st.session_state.page == "dashboard":

    st.sidebar.title("🛍️ MallQ")

    st.sidebar.success(
        f"Welcome {st.session_state.name}"
    )

    menu = st.sidebar.radio(
        "Navigation",
        [
            "🏠 Home",
            "🔍 Search Products",
            "📍 Store Locator",
            "🎁 Offers",
            "🤖 Recommendations",
            "❤️ Wishlist",
            "🛒 Cart",
            "🎡 Spin & Win",
            "🏆 Rewards"
        ]
    )

    # HOME
    if menu == "🏠 Home":

        st.markdown(f"""
        <div class="hero">
            <h1>Hello {st.session_state.name} 👋</h1>
            <h3>Welcome to MallQ</h3>
        </div>
        """, unsafe_allow_html=True)

        st.write("")

        c1, c2, c3 = st.columns(3)

        c1.metric("Stores", "120+")
        c2.metric("Products", "15,000+")
        c3.metric("Deals Today", "250+")

        st.success(
            "Find products, compare prices and discover offers instantly."
        )

    # SEARCH
    elif menu == "🔍 Search Products":

        st.header("🔍 Search Products")

        search = st.text_input(
            "Search for a product"
        )

        result = products

        if search:

            result = products[
                products["Product"].str.contains(
                    search,
                    case=False
                )
            ]

        st.dataframe(
            result,
            use_container_width=True
        )

        product = st.selectbox(
            "Choose Product",
            products["Product"]
        )

        col1, col2 = st.columns(2)

        with col1:

            if st.button("❤️ Add To Wishlist"):

                st.session_state.wishlist.append(
                    product
                )

                st.success(
                    "Added to Wishlist"
                )

        with col2:

            if st.button("🛒 Add To Cart"):

                st.session_state.cart.append(
                    product
                )

                st.success(
                    "Added to Cart"
                )

    # STORE LOCATOR
    elif menu == "📍 Store Locator":

        st.header("📍 Store Locator")

        store = st.selectbox(
            "Select Store",
            products["Store"]
        )

        row = products[
            products["Store"] == store
        ].iloc[0]

        st.success(
            f"{store} is located on {row['Floor']}"
        )

    # OFFERS
    elif menu == "🎁 Offers":

        st.header("🎁 Today's Offers")

        for _, row in products.iterrows():

            st.info(
                f"{row['Store']} | {row['Product']} | {row['Offer']}"
            )

    # RECOMMENDATIONS
    elif menu == "🤖 Recommendations":

        st.header("🤖 Smart Recommendations")

        budget = st.slider(
            "Select Your Budget",
            1000,
            100000,
            10000
        )

        filtered = products[
            products["Price"] <= budget
        ]

        st.dataframe(filtered)

        if st.button("Recommend Product"):

            if len(filtered) > 0:

                best = filtered.sort_values(
                    by="Price",
                    ascending=False
                ).iloc[0]

                st.success(
                    f"Recommended: {best['Product']}"
                )

                st.balloons()

    # WISHLIST
    elif menu == "❤️ Wishlist":

        st.header("❤️ Wishlist")

        if len(st.session_state.wishlist) == 0:
            st.info("Wishlist Empty")
        else:
            st.write(st.session_state.wishlist)

    # CART
    elif menu == "🛒 Cart":

        st.header("🛒 Shopping Cart")

        if len(st.session_state.cart) == 0:
            st.info("Cart Empty")
        else:
            st.write(st.session_state.cart)

    # SPIN & WIN
    elif menu == "🎡 Spin & Win":

        st.header("🎡 Spin & Win")

        if st.button("SPIN NOW"):

            rewards = [
                "10% OFF",
                "20% OFF",
                "50 Reward Points",
                "Free Coffee",
                "Buy 1 Get 1"
            ]

            reward = random.choice(rewards)

            st.success(
                f"You Won: {reward}"
            )

            st.balloons()

    # REWARDS
    elif menu == "🏆 Rewards":

        st.header("🏆 MallQ Rewards")

        st.metric(
            "Reward Points",
            "2450"
        )

        st.progress(70)

        st.success(
            "550 points away from Gold Membership!"
        )