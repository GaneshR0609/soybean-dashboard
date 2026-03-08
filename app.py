import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")
st.title("🌾 Soybean Commodity Dashboard")

# Load Data
data2 = pd.read_csv("soybean_data.csv")
data2['Date'] = pd.to_datetime(data2['Date'], errors='coerce')
data2['Month'] = data2['Date'].dt.month
data2['Year'] = data2['Date'].dt.year

data2['Modal_Priceperquintal'] = pd.to_numeric(
    data2['Modal_Priceperquintal'], errors='coerce'
)

# Sidebar Filter
st.sidebar.header("🔎 Filters")
market_filter = st.sidebar.multiselect(
    "Select Market",
    options=data2["Market"].unique(),
    default=data2["Market"].unique()
)
# -----------------------------
# Create Season Column
# -----------------------------

def season_map(month):
    if month in [1, 2]:
        return "Winter"
    elif month in [3, 4]:
        return "Spring"
    elif month in [5, 6]:
        return "Summer"
    elif month in [7, 8]:
        return "Monsoon"
    elif month in [9, 10]:
        return "Autumn"
    else:
        return "Prewinter"

data2 ["Season"] = data2 ["Month"].apply(season_map)
filtered = data2[data2["Market"].isin(market_filter)]

# -------------------------
# KPI Section
# -------------------------
col1, col2, col3 = st.columns(3)

col1.metric("Total Records", len(filtered))
col2.metric("Average Price", round(filtered['Modal_Priceperquintal'].mean(),2))
col3.metric("Total Arrivals", round(filtered['Arrivals_Tonnes'].sum(),2))

st.markdown("---")

# -------------------------
# Tabs
# -------------------------
tab1, tab2, tab3, tab4 = st.tabs(["📊 OVERVIEW", "📈 SEASONAL ANALYSIS", "📅 MONTHLY TRENDS","📅 YEARLY TRENDS"])

# -------------------------
# Tab 1 – OVERVIEW
# -------------------------
with tab1:

    col1, col2 = st.columns(2)

    # Price Distribution
    fig1 = px.histogram(filtered, x="Modal_Priceperquintal",
                        nbins=40, color="Market",
                        title="Price Distribution")
    col1.plotly_chart(fig1, use_container_width=True)

    # Arrivals Distribution
    fig2 = px.histogram(filtered, x="Arrivals_Tonnes",
                        nbins=40, color="Market",
                        title="Arrivals Distribution")
    col2.plotly_chart(fig2, use_container_width=True)

    col3, col4 = st.columns(2)

    # Price vs Arrivals Scatter
    fig3 = px.scatter(filtered,
                      x="Arrivals_Tonnes",
                      y="Modal_Priceperquintal",
                      color="Market",
                      title="Price vs Arrivals")
    col3.plotly_chart(fig3, use_container_width=True)

    # Correlation Heatmap
    corr = filtered[["Modal_Priceperquintal","Arrivals_Tonnes","Month","Year"]].corr()
    fig4 = px.imshow(corr, text_auto=True,
                     title="Correlation Heatmap")
    col4.plotly_chart(fig4, use_container_width=True)
# -------------------------
# Tab 2 – SEASONAL ANALYSIS
# -------------------------
with tab2:

    col1, col2 = st.columns(2)

    # Price by Season
    fig5 = px.box(filtered, x="Season",
                  y="Modal_Priceperquintal",
                  color="Season",
                  title="Price by Season")
    col1.plotly_chart(fig5, use_container_width=True)

    # Arrivals by Season
    fig6 = px.box(filtered, x="Season",
                  y="Arrivals_Tonnes",
                  color="Season",
                  title="Arrivals by Season")
    col2.plotly_chart(fig6, use_container_width=True)

    col3, col4 = st.columns(2)

    # Seasonal Avg Price
    seasonal_avg = filtered.groupby("Season")["Modal_Priceperquintal"].mean().reset_index()
    fig7 = px.bar(seasonal_avg, x="Season",
                  y="Modal_Priceperquintal",
                  color="Season",
                  title="Average Seasonal Price")
    col3.plotly_chart(fig7, use_container_width=True)

    # Seasonal Avg Arrivals
    seasonal_arr = filtered.groupby("Season")["Arrivals_Tonnes"].mean().reset_index()
    fig8 = px.bar(seasonal_arr, x="Season",
                  y="Arrivals_Tonnes",
                  color="Season",
                  title="Average Seasonal Arrivals")
    col4.plotly_chart(fig8, use_container_width=True)
# -------------------------
# Tab 3 – MONTHLY TRENDS
# -------------------------
with tab3:

    col1, col2 = st.columns(2)

    monthly_avg = filtered.groupby("Month")["Modal_Priceperquintal"].mean().reset_index()
    fig9 = px.line(monthly_avg, x="Month",
                   y="Modal_Priceperquintal",
                   markers=True,
                   title="Monthly Avg Price")
    col1.plotly_chart(fig9, use_container_width=True)

    monthly_arr = filtered.groupby("Month")["Arrivals_Tonnes"].sum().reset_index()
    fig10 = px.line(monthly_arr, x="Month",
                    y="Arrivals_Tonnes",
                    markers=True,
                    title="Monthly Arrivals")
    col2.plotly_chart(fig10, use_container_width=True)

    col3, col4 = st.columns(2)

    fig11 = px.box(filtered, x="Month",
                   y="Modal_Priceperquintal",
                   color="Month",
                   title="Monthly Price Boxplot")
    col3.plotly_chart(fig11, use_container_width=True)

    fig12 = px.scatter(filtered,
                       x="Month",
                       y="Modal_Priceperquintal",
                       color="Season",
                       title="Monthly Price Seasonal Spread")
    col4.plotly_chart(fig12, use_container_width=True)

# -------------------------
# Tab 4 – YEARLY TRENDS
# -------------------------

with tab4:

    col1, col2 = st.columns(2)

    yearly_price = filtered.groupby("Year")["Modal_Priceperquintal"].mean().reset_index()
    fig13 = px.line(yearly_price, x="Year",
                    y="Modal_Priceperquintal",
                    markers=True,
                    title="Yearly Avg Price")
    col1.plotly_chart(fig13, use_container_width=True)

    yearly_arr = filtered.groupby("Year")["Arrivals_Tonnes"].sum().reset_index()
    fig14 = px.bar(yearly_arr, x="Year",
                   y="Arrivals_Tonnes",
                   title="Yearly Arrivals")
    col2.plotly_chart(fig14, use_container_width=True)

    col3, col4 = st.columns(2)

    market_year = filtered.groupby(["Year","Market"])["Modal_Priceperquintal"].mean().reset_index()
    fig15 = px.line(market_year,
                    x="Year",
                    y="Modal_Priceperquintal",
                    color="Market",
                    markers=True,
                    title="Market-wise Price Trend")
    col3.plotly_chart(fig15, use_container_width=True)

    fig16 = px.box(filtered,
                   x="Year",
                   y="Modal_Priceperquintal",
                   color="Market",
                   title="Year-wise Price Distribution")
    col4.plotly_chart(fig16, use_container_width=True)