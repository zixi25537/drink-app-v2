import json
from pathlib import Path

import streamlit as st


MENU_FILE = Path(__file__).with_name("menu.json")


def load_menu():
    """從 menu.json 讀取飲料名稱和價格。"""
    try:
        with MENU_FILE.open(encoding="utf-8") as menu_file:
            menu = json.load(menu_file)
    except (OSError, json.JSONDecodeError):
        return {}

    if not isinstance(menu, dict):
        return {}

    return {
        name: price
        for name, price in menu.items()
        if isinstance(name, str) and name.strip() and isinstance(price, (int, float))
    }


def calculate_total_cups(orders):
    """計算目前送出的訂單杯數。"""
    return len(orders)


def calculate_total_amount(orders):
    """計算目前送出的訂單總金額。"""
    return sum(order["價格"] for order in orders)


def main():
    st.set_page_config(page_title="飲料點單", page_icon="🥤")
    st.title("🥤 班級飲料點單")
    st.write("填寫資料並選擇飲料，確認價格後送出訂單。")

    menu = load_menu()
    if not menu:
        st.error("目前沒有可點的飲料，請確認 menu.json 裡有品項和價格。")
        st.stop()

    if "orders" not in st.session_state:
        st.session_state.orders = []

    with st.form("drink_order_form"):
        seat_number = st.text_input("座號")
        name = st.text_input("姓名")
        drink = st.selectbox("飲料", list(menu.keys()))
        st.write(f"品項價格：**{menu[drink]} 元**")
        sugar = st.selectbox("甜度", ["正常糖", "少糖", "半糖", "微糖", "無糖"])
        ice = st.selectbox("冰塊", ["正常冰", "少冰", "微冰", "去冰", "熱飲"])
        submitted = st.form_submit_button("送出訂單")

    if submitted:
        if not seat_number.strip() or not name.strip():
            st.error("請填寫座號和姓名。")
        else:
            st.session_state.orders.append(
                {
                    "座號": seat_number.strip(),
                    "姓名": name.strip(),
                    "飲料品項": drink,
                    "甜度": sugar,
                    "冰塊": ice,
                    "價格": menu[drink],
                }
            )
            st.success(f"{name.strip()}，訂單已送出！價格是 {menu[drink]} 元。")


if __name__ == "__main__":
    main()
