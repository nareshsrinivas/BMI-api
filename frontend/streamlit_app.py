import streamlit as st
import httpx
from typing import Optional

# Safe default if no secrets file
try:
    API_BASE = st.secrets["api_base"]
except Exception:
    API_BASE = "http://127.0.0.1:8000"

st.set_page_config(page_title="BMI Manager", layout="centered")
st.title("BMI Manager (CRUD)")

menu = st.sidebar.radio("Menu", ["Create", "List", "Get", "Update", "Delete"])

client = httpx.Client(timeout=10.0)

if menu == "Create":
    st.header("Create BMI record")
    name = st.text_input("Name (optional)")
    weight = st.number_input("Weight (kg)", min_value=0.1, value=70.0, step=0.1)
    height = st.number_input("Height (m)", min_value=0.1, value=1.75, step=0.01)
    notes = st.text_area("Notes (optional)")

    if st.button("Create"):
        payload = {"name": name or None, "weight_kg": weight, "height_m": height, "notes": notes or None}
        try:
            r = client.post(f"{API_BASE}/bmi/", json=payload)
            r.raise_for_status()
            st.success("Created")
            st.json(r.json())
        except Exception as e:
            st.error(f"Failed: {e}")

elif menu == "List":
    st.header("List BMI records")
    page = st.number_input("Page", min_value=1, value=1)
    size = st.number_input("Size", min_value=1, max_value=200, value=10)
    if st.button("Fetch"):
        try:
            r = client.get(f"{API_BASE}/bmi/", params={"page": page, "size": size})
            r.raise_for_status()
            data = r.json()
            st.write(f"Total: {data['total']}")
            st.dataframe(data["items"])
        except Exception as e:
            st.error(f"Failed: {e}")

elif menu == "Get":
    st.header("Get record by ID")
    rec_id = st.number_input("ID", min_value=1, value=1)
    if st.button("Fetch"):
        try:
            r = client.get(f"{API_BASE}/bmi/{rec_id}")
            r.raise_for_status()
            st.json(r.json())
        except httpx.HTTPStatusError as e:
            st.error(f"Error: {e.response.status_code} - {e.response.text}")
        except Exception as e:
            st.error(f"Failed: {e}")

elif menu == "Update":
    st.header("Update record")
    rec_id = st.number_input("ID", min_value=1, value=1)
    name = st.text_input("Name (optional)")
    weight = st.number_input("Weight (kg)", min_value=0.1, value=70.0, step=0.1)
    height = st.number_input("Height (m)", min_value=0.1, value=1.75, step=0.01)
    notes = st.text_area("Notes (optional)")

    if st.button("Update"):
        payload = {}
        if name: payload["name"] = name
        if weight: payload["weight_kg"] = float(weight)
        if height: payload["height_m"] = float(height)
        if notes: payload["notes"] = notes
        try:
            r = client.put(f"{API_BASE}/bmi/{rec_id}", json=payload)
            r.raise_for_status()
            st.success("Updated")
            st.json(r.json())
        except httpx.HTTPStatusError as e:
            st.error(f"Error: {e.response.status_code} - {e.response.text}")
        except Exception as e:
            st.error(f"Failed: {e}")

elif menu == "Delete":
    st.header("Delete record")
    rec_id = st.number_input("ID", min_value=1, value=1)
    if st.button("Delete"):
        try:
            r = client.delete(f"{API_BASE}/bmi/{rec_id}")
            if r.status_code == 204:
                st.success("Deleted")
            else:
                st.error(f"Failed: {r.status_code} - {r.text}")
        except Exception as e:
            st.error(f"Failed: {e}")

