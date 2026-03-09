import streamlit as st
import json

# Page config
st.set_page_config(page_title="Dairy Store", layout="wide")

# Load CSS
def load_css():
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# Load products
def load_products():
    with open("products.json") as f:
        return json.load(f)

# Save products
def save_products(products):
    with open("products.json","w") as f:
        json.dump(products,f,indent=4)

products = load_products()

# Cart session
if "cart" not in st.session_state:
    st.session_state.cart = []

# Sidebar
page = st.sidebar.selectbox(
    "Navigation",
    ["Home","Products","Cart","Admin"]
)

st.sidebar.title("🥛 Dairy Store")

# HOME PAGE
if page == "Home":

    st.markdown("<h1 class='title'>Welcome to Dairy Store</h1>",unsafe_allow_html=True)

    st.write("Fresh and organic dairy products delivered to your home.")

# PRODUCTS PAGE
elif page == "Products":

    st.markdown("<h1 class='title'>Available Products</h1>",unsafe_allow_html=True)

    cols = st.columns(3)

    for i,p in enumerate(products):

        with cols[i%3]:

            st.markdown(
            f"""
            <div class="product-card">
            <img src="{p['image']}" class="product-img" width="100%">
            <h4>{p['name']}</h4>
            <p class="price">₹{p['price']}</p>
            </div>
            """,
            unsafe_allow_html=True
            )

            if st.button("Add to Cart",key=p["id"]):
                st.session_state.cart.append(p)
                st.success("Added to cart")

# CART PAGE
elif page == "Cart":

    st.title("🛒 Shopping Cart")

    total = 0

    if len(st.session_state.cart) == 0:
        st.info("Cart is empty")

    for item in st.session_state.cart:

        col1,col2,col3 = st.columns([2,1,1])

        col1.write(item["name"])
        col2.write("₹"+str(item["price"]))

        total += item["price"]

    st.subheader(f"Total: ₹{total}")

    if st.button("Checkout"):
        st.success("Order placed successfully!")
        st.session_state.cart=[]

# ADMIN PAGE
elif page == "Admin":

    st.title("Admin Panel")

    name = st.text_input("Product Name")
    price = st.number_input("Price",0)
    image = st.text_input("Image URL")

    if st.button("Add Product"):

        new_product={
            "id":len(products)+1,
            "name":name,
            "price":price,
            "image":image
        }

        products.append(new_product)
        save_products(products)

        st.success("Product Added")

    st.subheader("Existing Products")

    for p in products:
        st.write(p["name"],"₹"+str(p["price"]))