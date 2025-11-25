import streamlit as st

# Initialize connection.
conn = st.connection('mysql', type='sql')

# Perform query.
df = conn.query('SELECT * from users;', ttl=600)

# Print results.
st.dataframe(df)