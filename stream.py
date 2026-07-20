# %%
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
st.set_page_config(page_title='Manufacturing Dashboard',layout='centered')
st.title("Manufacturing & Invetory Dashboard")
file=pd.read_csv('Cleaned_manufacturing_data.csv')
file


# %%
supplier = st.sidebar.multiselect(
    "Supplier",
    file["Supplier"].unique(),
    default=file["Supplier"].unique()
)

status = st.sidebar.multiselect(
    "Status",
    file["Status"].unique(),
    default=file["Status"].unique()
)
material=st.sidebar.multiselect(
    "Material Name",
    file["Material Name"].unique(),
    default=file["Material Name"].unique()
)
machine=st.sidebar.multiselect(
    "Machine ID",
    file["Machine ID"].unique(),
    default=file["Machine ID"].unique()
)


file=file[
    (file["Supplier"].isin(supplier)) &
    (file["Status"].isin(status)) &
    (file["Material Name"].isin(material)) &
    (file["Machine ID"].isin(machine))
]

col1,col2,col3,col4= st.columns(4)
col1.metric("Total Stock", file["Quantity in Stock"].sum()) 

col2.metric("Work Orders", file["Work Order ID"].nunique())
col3.metric("Suppliers", file["Supplier"].nunique())
col4.metric("Avg Price", round(file["Unit Price"].mean(), 2))

# %%
fig_col1,fig_col2, fig_col3= st.columns(3)
with fig_col1:
    fig, ax = plt.subplots()

    status=file['Status'].value_counts()   
    status.plot(kind='pie',labels=status.index,autopct="%1.1f%%",textprops={'color':'white','fontsize':14},pctdistance=0.85,radius=1.2)
    ax.set_title("Status Distribution")
    ax.set_ylabel("")
    st.pyplot(fig)
with fig_col2:
    fig, ax = plt.subplots()
    stock=file.groupby('Material Name')['Quantity in Stock'].sum().sort_values()
    ax.hlines(y=stock.index,xmin=0,xmax=stock.values,colors='skyblue',linewidth=3)
    ax.plot(stock.values,stock.index,"o",color='navy',markersize=8)
    ax.set_title("Stock by Material",fontweight='bold')
    ax.set_xlabel('Quantity in Stock')
    ax.set_ylabel('Material Name ')

    st.pyplot(fig)
with fig_col3:
    fig, ax=plt.subplots()
    supplier=file.groupby("Supplier")["Unit Price"].mean()
    supplier.plot(kind="barh",ax=ax,color="teal")
    ax.set_title("Average Unit Price",fontweight='bold')
    st.pyplot(fig)
row1_col1, row2_col2, row3_col3 = st.columns(3)

with row1_col1:
    fig, ax = plt.subplots(figsize=(6,4))
    sns.barplot(
        data=file,
        x="Machine ID",
        y="Downtime Duration (hrs)",
        estimator=sum,
        hue="Machine ID",
        palette="viridis",
        legend=False,
        ax=ax
    )
    ax.set_title("Downtime by Machine",fontweight='bold')
    plt.xticks(rotation=45)
    st.pyplot(fig)

with row2_col2:
    fig, ax = plt.subplots(figsize=(6,4))
    sns.countplot(
        data=file,
        x="Downtime Reason",
        ax=ax
    )
    ax.set_title("Downtime Analysis by Reason",fontweight='bold')
    plt.xticks(rotation=80)
    st.pyplot(fig)

with row3_col3:
    fig, ax = plt.subplots(figsize=(6,4))
    sns.histplot(
        data=file,
        x="Unit Price",
        bins=15,
        kde=True,
        color="steelblue",
        ax=ax
    )
    ax.set_title("Distribution of Unit Price",fontweight='bold')
    ax.set_xlabel("Unit Price")
    ax.set_ylabel("Count")
    st.pyplot(fig)

    
st.subheader("Manufacturing Data")

st.dataframe(file)
