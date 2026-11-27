import streamlit as st
import pandas as pd

st.set_page_config(page_title="Executive Analytics Dashboard", page_icon="📊", layout="wide")
st.title("📊 Executive Sales Analytics Dashboard")
st.caption("Sample capstone project using synthetic sales data. Explore revenue, profit, products, and regions.")

@st.cache_data
def load_data():
    df=pd.read_csv("data/sales.csv")
    df['date']=pd.to_datetime(df['date'])
    df['profit']=df['revenue']-df['cost']
    return df

df=load_data()
with st.sidebar:
    st.header("Filters")
    region=st.multiselect("Region", sorted(df.region.unique()), default=list(df.region.unique()))
    product=st.multiselect("Product", sorted(df.product.unique()), default=list(df.product.unique()))
    channel=st.multiselect("Channel", sorted(df.channel.unique()), default=list(df.channel.unique()))
    date_range=st.date_input("Date range", (df.date.min().date(), df.date.max().date()))

filtered=df[df.region.isin(region)&df.product.isin(product)&df.channel.isin(channel)]
if isinstance(date_range,tuple) and len(date_range)==2:
    filtered=filtered[(filtered.date.dt.date>=date_range[0])&(filtered.date.dt.date<=date_range[1])]

if filtered.empty:
    st.warning("No records match these filters.")
else:
    revenue=filtered.revenue.sum(); profit=filtered.profit.sum(); units=filtered.units.sum(); margin=(profit/revenue*100) if revenue else 0
    c1,c2,c3,c4=st.columns(4)
    c1.metric("Total Revenue",f"₹{revenue:,.0f}")
    c2.metric("Total Profit",f"₹{profit:,.0f}")
    c3.metric("Units Sold",f"{units:,}")
    c4.metric("Profit Margin",f"{margin:.1f}%")
    st.subheader("Revenue over time")
    daily=filtered.groupby(filtered.date.dt.to_period('M').astype(str)).revenue.sum().rename("Revenue")
    st.line_chart(daily)
    left,right=st.columns(2)
    with left:
        st.subheader("Revenue by product")
        st.bar_chart(filtered.groupby('product').revenue.sum().sort_values(ascending=False))
    with right:
        st.subheader("Revenue by region")
        st.bar_chart(filtered.groupby('region').revenue.sum().sort_values(ascending=False))
    st.subheader("Sales records")
    st.dataframe(filtered.sort_values('date',ascending=False),use_container_width=True)
    st.download_button("Download filtered CSV",filtered.to_csv(index=False),"filtered_sales.csv","text/csv")

st.markdown("---")
st.markdown("**Business insight prompt:** Which product and region generate the strongest revenue and profit? What actions could improve margin?")
