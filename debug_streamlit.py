print("Starting Streamlit Import Test...")
try:
    import streamlit as st
    print("✅ Streamlit Imported Successfully")
    print(f"Version: {st.__version__}")
except Exception as e:
    print(f"❌ Streamlit Import Failed: {e}")
