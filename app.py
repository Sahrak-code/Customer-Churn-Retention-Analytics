from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Customer Churn & Retention Intelligence", page_icon="📊", layout="wide")
DATA = Path("data/processed/customers_clean.csv")
st.title("📊 Customer Churn & Retention Intelligence")
st.caption("Interactive portfolio project | IBM Telco sample dataset | SQL + Python + Power BI")
if not DATA.exists():
    st.warning("The processed dataset is missing. Run these commands in the project folder: `python download_data.py` then `python src/prepare_data.py`.")
    st.stop()
df = pd.read_csv(DATA)

with st.sidebar:
    st.header("Explore customers")
    contracts = st.multiselect("Contract", sorted(df.Contract.dropna().unique()), default=sorted(df.Contract.dropna().unique()))
    internet = st.multiselect("Internet service", sorted(df.InternetService.dropna().unique()), default=sorted(df.InternetService.dropna().unique()))
    status = st.multiselect("Customer status", ["Churned", "Retained"], default=["Churned", "Retained"])
    tenure = st.slider("Tenure (months)", 0, 72, (0,72))

f = df[df.Contract.isin(contracts) & df.InternetService.isin(internet) & df.CustomerStatus.isin(status) & df.tenure.between(*tenure)]
if f.empty:
    st.info("No customers match these filters.")
    st.stop()
churned = int(f.ChurnFlag.sum()); total = len(f)
cols = st.columns(4)
cols[0].metric("Customers", f"{total:,}")
cols[1].metric("Churn rate", f"{f.ChurnFlag.mean()*100:.1f}%")
cols[2].metric("Churned", f"{churned:,}")
cols[3].metric("Monthly revenue at risk", f"${f.loc[f.ChurnFlag.eq(1),'MonthlyCharges'].sum():,.0f}")

tab1, tab2, tab3, tab4 = st.tabs(["Overview", "Segments", "Customer Explorer", "Retention Simulator"])
with tab1:
    a,b = st.columns(2)
    with a:
        g=f.groupby("Contract",as_index=False).agg(Customers=("customerID","count"),ChurnRate=("ChurnFlag","mean")); g["ChurnRate"]*=100
        st.plotly_chart(px.bar(g,x="Contract",y="ChurnRate",color="Contract",title="Churn rate by contract (%)"),use_container_width=True)
    with b:
        g=f.groupby("TenureGroup",observed=False,as_index=False).agg(ChurnRate=("ChurnFlag","mean")); g["ChurnRate"]*=100
        st.plotly_chart(px.bar(g,x="TenureGroup",y="ChurnRate",title="Churn rate by tenure (%)"),use_container_width=True)
    st.plotly_chart(px.histogram(f,x="MonthlyCharges",color="CustomerStatus",barmode="overlay",title="Monthly charges by customer status"),use_container_width=True)
with tab2:
    dimension=st.selectbox("Compare segment by",["Contract","InternetService","PaymentMethod","TechSupport","OnlineSecurity","TenureGroup"])
    g=f.groupby(dimension,observed=False,as_index=False).agg(Customers=("customerID","count"),Churned=("ChurnFlag","sum"),AvgMonthlyCharge=("MonthlyCharges","mean"))
    g["ChurnRatePct"]=(g.Churned/g.Customers*100).round(2)
    st.dataframe(g,use_container_width=True,hide_index=True)
    st.plotly_chart(px.bar(g,x=dimension,y="ChurnRatePct",color="ChurnRatePct",title=f"Churn rate by {dimension}"),use_container_width=True)
with tab3:
    q=st.text_input("Search customer ID")
    view=f[f.customerID.str.contains(q,case=False,na=False)] if q else f
    st.dataframe(view[["customerID","tenure","Contract","InternetService","PaymentMethod","MonthlyCharges","TotalCharges","CustomerStatus"]].head(500),use_container_width=True,hide_index=True)
    st.download_button("Download filtered customer data",view.to_csv(index=False).encode("utf-8"),"filtered_customers.csv","text/csv")
with tab4:
    st.write("Explore a hypothetical retention scenario. This is an assumption-based calculator, not a prediction or measured campaign result.")
    rate=st.slider("Share of currently churned customers hypothetically retained (%)",0,100,20,5)
    months=st.slider("Illustrative revenue period (months)",1,12,6)
    saved= f.loc[f.ChurnFlag.eq(1),"MonthlyCharges"].sum()*(rate/100)*months
    st.metric("Illustrative revenue retained",f"${saved:,.0f}")
    st.caption("Assumes selected churned customers would have continued paying their current monthly charge for the chosen period. Excludes costs, discounts and future behavior.")

st.divider()
st.caption("Dataset: IBM Telco Customer Churn sample. Fictional company data for learning; not live customer records.")
