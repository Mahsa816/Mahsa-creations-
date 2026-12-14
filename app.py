import streamlit as st
import pandas as pd
import plotly.express as px
st.title("Mahsa creations")
data = {"art-name": ["omid vahi", "derakhshesh", "hasrat",  "zibaye bi tekrar", "jam", "mandegar", "aghebat didar", "sar aghaz", "tolu", "bitab", "akharin lahze", "gorg o mish"], 
        "price":[80000000, 150000000, 50000000, 70000000, 90000000, 30000000, 45000000, 100000000, 60000000, 35000000, 56000000, 47000000],
        "type":["oil painting", "photography", "sculpture", "water color", "modern art", "portrait photography", "modern art", "oil painting", "water color", "photography", "oil painting", "sculpture", ],
        "status":["available", "sold", "sold", "available", "sold", "sold", "sold","available","available", "sold", "sold", "available"],
        "rating":[9, 8, 9, 10, 7, 9, 10, 8, 9, 7, 8, 10, ]}
df = pd.DataFrame(data)
st.write("### creations:")
st.dataframe(df)
st.write("### Filter creations:")
selected_status = st.selectbox("select status:",["All", "sold", "available"])
if selected_status == "All":  
        filtered_df = df
else:
        filtered_df = df[df["status"] == selected_status]  
        st.dataframe(filtered_df)      
        st.write("### filtered Chart:")
        grooped_filtered = filtered_df.groupby("type")["price"].mean().reset_index()
        fig_filtered = px.bar(grooped_filtered, x="type" , y="price")
        st.plotly_chart(fig_filtered, use_container_width=True)
        