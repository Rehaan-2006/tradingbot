import os
import streamlit as st
from dotenv import load_dotenv
from bot import setup_logger
from bot.orders import place_market_order, place_limit_order
from bot.validators import ValidationError
from bot.client import BinanceAPIException

# Load environment variables
load_dotenv()

# Initialize logger so Streamlit writes to terminal and trading_bot.log
setup_logger()  # <--- 2. Call it before anything else runs

# Configure the Streamlit page
st.set_page_config(page_title="Binance Trading Bot", page_icon="📈", layout="centered")

st.title("📈 Binance Futures Testnet Bot")
st.markdown("A lightweight UI for placing testnet orders.")

# Sidebar Configuration Status
st.sidebar.header("System Status")
api_key = os.getenv("BINANCE_API_KEY")
api_secret = os.getenv("BINANCE_API_SECRET")

if not api_key or not api_secret:
    st.sidebar.error("❌ API Keys missing in .env file")
else:
    st.sidebar.success("✅ API Keys loaded securely")

# Order Entry Form
with st.form("order_form"):
    st.subheader("Configure New Order")
    
    col1, col2 = st.columns(2)
    
    with col1:
        symbol = st.text_input("Symbol", value="BTCUSDT").upper()
        order_type = st.selectbox("Order Type", ["MARKET", "LIMIT"])
        
    with col2:
        side = st.selectbox("Side", ["BUY", "SELL"])
        quantity = st.number_input("Quantity", min_value=0.001, value=0.01, step=0.01, format="%.3f")
    
    # Conditionally show the price field depending on the order type
    price = None
    if order_type == "LIMIT":
        price = st.number_input("Limit Price (USDT)", min_value=0.0, value=60000.0, step=100.0)
        
    # The submit button
    submitted = st.form_submit_button("Place Order Now", type="primary")

# Execution Logic
if submitted:
    if not api_key or not api_secret:
        st.error("Please configure your .env file with Binance keys before trading.")
    else:
        with st.spinner(f"Sending {order_type} {side} order to Binance..."):
            try:
                # Dispatch to the correct order logic
                if order_type == "MARKET":
                    result = place_market_order(symbol, side, quantity)
                elif order_type == "LIMIT":
                    result = place_limit_order(symbol, side, quantity, price)
                
                # Render the clean success response
                st.success("✅ Order Executed Successfully!")
                
                # Display the parsed dictionary nicely in Streamlit
                st.write("### Order Details")
                st.dataframe([result], use_container_width=True)
                
            except ValidationError as ve:
                st.error(f"⚠️ **Validation Error:** {ve}")
            except BinanceAPIException as bae:
                st.error(f"❌ **API Error:** {bae}")
            except Exception as e:
                st.error(f"🛑 **System Error:** {e}")