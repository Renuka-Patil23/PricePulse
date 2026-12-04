
import streamlit as st
import pandas as pd
import plotly.express as px


from analytics import (
    get_product_data,
    get_price_history,
    get_summary
)


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="PricePulse | Product Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #F5F5FA;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #211B3B, #39245F);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #292044;
    margin-bottom: 0;
}

.subtitle {
    color: #77738B;
    font-size: 14px;
    margin-bottom: 25px;
}

/* Sidebar Styling */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #211B3B, #39245F);
}

/* Sidebar Radio Options */

[data-testid="stSidebar"] div[role="radiogroup"] label {
    background: transparent;
    border-radius: 10px;
    padding: 10px 12px;
    margin-bottom: 7px;
    transition: all 0.2s ease;
}

/* Hover Effect */

[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: rgba(255, 255, 255, 0.12);
}

/* Selected Option */

[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
    background: rgba(196, 181, 253, 0.22);
    border: 1px solid rgba(196, 181, 253, 0.5);
}

.metric-card {
    background: linear-gradient(145deg, #FFFFFF, #F9F6FF);
    padding: 22px;
    border-radius: 18px;
    border: 1px solid #E9E1F7;
    box-shadow: 0 5px 18px rgba(76, 29, 149, 0.07);
    transition: all 0.3s ease;
}

.metric-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 25px rgba(76, 29, 149, 0.14);
    border-color: #C4B5FD;
}

.metric-label {
    color: #77738B;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    color: #292044;
    font-size: 27px;
    font-weight: 800;
    margin-top: 8px;
}

div[data-testid="stPlotlyChart"] {
    background: #FFFFFF;
    border: 1px solid #ECE6F5;
    border-radius: 16px;
    padding: 12px;
    box-shadow: 0 4px 15px rgba(40, 25, 75, 0.04);
    margin-bottom: 15px;
}

.section-title {
    color: #292044;
    font-size: 21px;
    font-weight: 700;
    margin-top: 25px;
}

div[data-testid="stDataFrame"] {
    border-radius: 12px;
}

[data-testid="stDataFrame"] {
    background-color: #FFFFFF !important;
    border: 1px solid #E4DDF2;
    border-radius: 12px;
}

[data-testid="stDataFrame"] * {
    color: #292044 !important;
}

.footer {
    color: #004280;
    font-size: 13px;
    font-weight: 600;
    text-align: center;
    padding: 12px;
}

/* Products Page Styling */

/* Search Input */
div[data-testid="stTextInput"] input {
    background: #FFFFFF !important;
    color: #292044 !important;
    border: 1px solid #D8C9F0 !important;
    border-radius: 10px !important;
}

div[data-testid="stTextInput"] input:focus {
    border-color: #8B5CF6 !important;
    box-shadow: 0 0 0 2px rgba(139, 92, 246, 0.15) !important;
}

/* Price Slider */
div[data-testid="stSlider"] {
    background: #FFFFFF;
    padding: 14px;
    border-radius: 12px;
    border: 1px solid #ECE6F5;
}

/* Product Table Container */
div[data-testid="stDataFrame"] {
    border: 1px solid #E4DDF2;
    border-radius: 12px;
    box-shadow: 0 4px 15px rgba(40, 25, 75, 0.04);
}

/* Products Page Text Visibility */

.main-title {
    color: #292044 !important;
    font-size: 34px;
    font-weight: 800;
}

.subtitle {
    color: #625B75 !important;
    font-size: 15px;
    font-weight: 500;
}

/* Slider Labels and Values */
div[data-testid="stSlider"] label,
div[data-testid="stSlider"] [data-testid="stMarkdownContainer"] p {
    color: #292044 !important;
    font-weight: 600 !important;
}

div[data-testid="stSlider"] [data-testid="stThumbValue"] {
    color: #4C1D95 !important;
}

/* Product Count */
.product-count {
    color: #4C1D95;
    background: #EDE5FF;
    border: 1px solid #D8C9F0;
    padding: 10px 15px;
    border-radius: 10px;
    font-size: 14px;
    font-weight: 700;
    margin: 15px 0;
}

/* Search Bar */
div[data-testid="stTextInput"] label p {
    color: #292044 !important;
    font-size: 14px !important;
    font-weight: 700 !important;
}

div[data-testid="stTextInput"] input {
    background: #FFFFFF !important;
    color: #292044 !important;
    border: 1.5px solid #C4B5FD !important;
    border-radius: 12px !important;
    min-height: 45px;
}

div[data-testid="stTextInput"] input::placeholder {
    color: #827A96 !important;
    opacity: 1 !important;
}

/* Slider */
div[data-testid="stSlider"] label p {
    color: #292044 !important;
    font-weight: 700 !important;
}

div[data-testid="stSlider"] {
    background: #FFFFFF;
    border: 1px solid #E9E1F7;
    border-radius: 14px;
    padding: 14px 18px 8px;
}

/* Product Count */
.product-count {
    background: #F0EAFE;
    color: #4C1D95;
    border: 1px solid #D8C9F0;
    padding: 12px 16px;
    border-radius: 12px;
    font-size: 14px;
    font-weight: 700;
    margin: 15px 0;
}

/* Table Container */
div[data-testid="stDataFrame"] {
    background: #FFFFFF !important;
    border: 1px solid #E4DDF2;
    border-radius: 14px;
    overflow: hidden;
    box-shadow: 0 5px 18px rgba(76, 29, 149, 0.06);
}

/* Table Toolbar */
div[data-testid="stElementToolbar"] button {
    color: #4C1D95 !important;
    background: #F5F0FF !important;
    border-radius: 8px !important;
}

div[data-testid="stElementToolbar"] svg {
    color: #4C1D95 !important;
    fill: #4C1D95 !important;
}

/* Search Label and Enter Hint */
div[data-testid="stTextInput"] label,
div[data-testid="stTextInput"] label p {
    color: #292044 !important;
    font-size: 14px !important;
    font-weight: 700 !important;
}

/* Press Enter Hint */
div[data-testid="stTextInput"] [data-testid="InputInstructions"] {
    color: #6D28D9 !important;
    font-size: 12px !important;
    font-weight: 600 !important;
    opacity: 1 !important;
}

/* Filter Products Heading */
div[data-testid="stMarkdownContainer"] h3 {
    color: #4C1D95 !important;
    font-weight: 700 !important;
}

/* Slider Label */
div[data-testid="stSlider"] label,
div[data-testid="stSlider"] label p {
    color: #292044 !important;
    font-weight: 700 !important;
}

/* Price History Dropdown */

div[data-testid="stSelectbox"] label p {
    color: #292044 !important;
    font-weight: 700 !important;
    font-size: 14px !important;
}

div[data-testid="stSelectbox"] [data-baseweb="select"] > div {
    background: #FFFFFF !important;
    color: #292044 !important;
    border: 1px solid #C4B5FD !important;
    border-radius: 12px !important;
}

div[data-testid="stSelectbox"] [data-baseweb="select"] * {
    color: #292044 !important;
}

/* Price History Summary Cards */

.history-card {
    background: linear-gradient(145deg, #FFFFFF, #F9F6FF);
    border: 1px solid #E9E1F7;
    border-radius: 16px;
    padding: 18px;
    box-shadow: 0 4px 15px rgba(76, 29, 149, 0.06);
}

.history-label {
    color: #77738B;
    font-size: 12px;
    font-weight: 600;
}

.history-value {
    color: #4C1D95;
    font-size: 23px;
    font-weight: 800;
    margin-top: 8px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown("# 📊 PricePulse")
    st.caption("SMART PRODUCT INTELLIGENCE")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        ["Overview", "Products", "Price History"]
    )

    st.divider()

    st.caption("Python • SQLite • Streamlit • Plotly")


# ==========================================
# LOAD DATABASE DATA
# ==========================================

products = get_product_data()
history = get_price_history()
summary = get_summary()


# ==========================================
# OVERVIEW PAGE
# ==========================================

if page == "Overview":

    st.markdown(
        '<p class="main-title">Dashboard Overview</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Track products, prices and market insights.</p>',
        unsafe_allow_html=True
    )

    if not products.empty:

        # KPI METRIC CARDS

        metrics = [
            ("Total Products", f'{summary["total_products"]:,}', "📦"),
            ("Average Price", f'£{summary["average_price"]:.2f}', "💰"),
            ("Lowest Price", f'£{summary["lowest_price"]:.2f}', "📉"),
            ("Highest Price", f'£{summary["highest_price"]:.2f}', "📈"),
            ("Average Rating", f'{summary["average_rating"]:.2f}/5', "⭐")
        ]

        columns = st.columns(5)

        for column, metric in zip(columns, metrics):

            with column:

                st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">{metric[2]} {metric[0]}</div>
                        <div class="metric-value">{metric[1]}</div>
                    </div>
                """, unsafe_allow_html=True)


        # PRICE DISTRIBUTION CHART

        st.markdown(
            '<p class="section-title">Price Distribution</p>',
            unsafe_allow_html=True
        )

        price_fig = px.histogram(
            products,
            x="current_price",
            nbins=25,
            title="Product Price Distribution",
            labels={"current_price": "Price (£)"},
            color_discrete_sequence=["#8064D9"]
        )

        price_fig.update_layout(
            template="plotly_white",
            plot_bgcolor="#FFFFFF",
            paper_bgcolor="#FFFFFF",
            font=dict(
                family="Inter",
                size=13,
                color="#292044"
            ),
            title_font=dict(size=20, color="#292044"),
            xaxis=dict(
                title_font_color="#292044",
                tickfont_color="#625B75",
                gridcolor="#EEEAF5"
            ),
            yaxis=dict(
                title_font_color="#292044",
                tickfont_color="#625B75",
                gridcolor="#EEEAF5"
            )
        )

        st.plotly_chart(
            price_fig,
            use_container_width=True,
            key="price_distribution_chart"
        )


        # RATING CHART AND CHEAPEST PRODUCTS

        col1, col2 = st.columns(2)

        with col1:

            st.markdown(
                '<p class="section-title">Rating Distribution</p>',
                unsafe_allow_html=True
            )

            rating_data = (
                products["rating"]
                .value_counts()
                .sort_index()
                .reset_index()
            )

            rating_data.columns = ["Rating", "Count"]

            rating_fig = px.bar(
                rating_data,
                x="Rating",
                y="Count",
                title="Products by Rating",
                color="Rating",
                color_discrete_sequence=[
                    "#4C1D95",
                    "#6D28D9",
                    "#8B5CF6",
                    "#A78BFA",
                    "#C4B5FD"
                ],
                text="Count"
            )

            rating_fig.update_traces(
                textposition="outside",
                textfont=dict(
                    family="Inter",
                    size=12,
                    color="#292044"
                ),
                marker_line_color="#FFFFFF",
                marker_line_width=1
            )

            rating_fig.update_layout(
                template="plotly_white",
                height=390,
                margin=dict(l=45, r=25, t=65, b=55),
                plot_bgcolor="#FFFFFF",
                paper_bgcolor="#FFFFFF",

                font=dict(
                    family="Inter",
                    size=13,
                    color="#292044"
                ),

                title=dict(
                    text="Products by Rating",
                    font=dict(size=19, color="#292044"),
                    x=0.03
                ),

                showlegend=False,

                coloraxis_showscale=False,

                xaxis=dict(
                    title=dict(
                        text="Product Rating",
                        font=dict(size=13, color="#292044")
                    ),
                    tickmode="array",
                    tickvals=[1, 2, 3, 4, 5],
                    ticktext=["1 Star", "2 Stars", "3 Stars", "4 Stars", "5 Stars"],
                    tickfont=dict(size=11, color="#292044"),
                    showgrid=False,
                    zeroline=False,
                    automargin=True
                ),

                yaxis=dict(
                    title=dict(
                        text="Number of Products",
                        font=dict(size=13, color="#292044")
                    ),
                    tickfont=dict(size=11, color="#292044"),
                    gridcolor="#EAE5F2",
                    showgrid=True,
                    zeroline=False,
                    rangemode="tozero",
                    automargin=True
                )
            )

            st.plotly_chart(
                rating_fig,
                use_container_width=True,
                key="rating_distribution_chart"
            )

        with col2:

            st.markdown(
                '<p class="section-title">Top 5 Cheapest Products</p>',
                unsafe_allow_html=True
            )

            cheapest = products.nsmallest(5, "current_price")
            cheapest["product_name"] = cheapest["product_name"].str.slice(0, 25) + "..."
            st.table(
                cheapest[
                    ["product_name", "current_price", "rating"]
                ].rename(columns={
                    "product_name": "Product Name",
                    "current_price": "Price (£)",
                    "rating": "Rating ⭐"
                }).style
                .format({
                    "Price (£)": "£{:.2f}",
                    "Rating ⭐": "{:.0f}/5"
                })
                .set_properties(**{
                    "background-color": "#FFFFFF",
                    "color": "#292044",
                    "border": "1px solid #E4DDF2",
                    "padding": "10px",
                    "text-align": "left"
                })
                .set_table_styles([
                    {
                        "selector": "th",
                        "props": [
                            ("background-color", "#EDE5FF"),
                            ("color", "#4C1D95"),
                            ("font-weight", "bold")
                        ]
                    }
                ])
            )
    else:

        st.warning("No products available. Please run the scraper first.")


# ==========================================
# PRODUCTS PAGE
# ==========================================

elif page == "Products":

    st.markdown(
        '<p class="main-title">Product Explorer</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Search, filter and compare products.</p>',
        unsafe_allow_html=True
    )

    if not products.empty:

        # SEARCH BAR

        search = st.text_input(
            "Search Products",
            placeholder="Enter product name...",
            key="product_search"
        )

        # PRICE FILTER

        min_price = float(products["current_price"].min())
        max_price = float(products["current_price"].max())

        st.markdown("### 💰 Filter Products by Price")

        if min_price < max_price:

            price_range = st.slider(
                "Select Price Range (£)",
                min_value=min_price,
                max_value=max_price,
                value=(min_price, max_price),
                format="£%.2f",
                key="product_price_filter"
            )

            filtered = products[
                (products["current_price"] >= price_range[0]) &
                (products["current_price"] <= price_range[1])
            ].copy()

        else:
            filtered = products.copy()

        # SEARCH FILTER

        if search:
            filtered = filtered[
                filtered["product_name"].str.contains(
                    search,
                    case=False,
                    na=False
                )
            ]

        # PRODUCT COUNT

        st.markdown(
            f"""
            <div class="product-count">
                📦 {len(filtered):,} Products Found
            </div>
            """,
            unsafe_allow_html=True
        )

        # PRODUCT TABLE

        if not filtered.empty:

            display_df = filtered.copy()

            # Shorten long product names for display

            display_df["product_name"] = (
                display_df["product_name"]
                .fillna("")
                .apply(
                    lambda name: name[:38] + "..."
                    if len(name) > 38 else name
                )
            )

            # Rename columns

            display_df = display_df.rename(columns={
                "product_name": "Product Name",
                "current_price": "Price (£)",
                "rating": "Rating",
                "availability": "Availability",
                "product_url": "Product Link"
            })

            # Select available columns

            preferred_columns = [
                "Product Name",
                "Price (£)",
                "Rating",
                "Availability",
                "Product Link"
            ]

            visible_columns = [
                col for col in preferred_columns
                if col in display_df.columns
            ]

            display_df = display_df[visible_columns]

            # Table Styling

            styled_df = (
                display_df.style
                .set_properties(**{
                    "background-color": "#FFFFFF",
                    "color": "#292044",
                    "border": "1px solid #E9E1F7",
                    "padding": "10px",
                    "font-size": "13px"
                })
                .set_table_styles([
                    {
                        "selector": "th",
                        "props": [
                            ("background-color", "#EDE5FF"),
                            ("color", "#4C1D95"),
                            ("font-weight", "bold"),
                            ("padding", "12px"),
                            ("border", "1px solid #D8C9F0")
                        ]
                    }
                ])
            )

            # Column Configuration

            column_settings = {
                "Product Name": st.column_config.TextColumn(
                    "Product Name",
                    width="medium"
                ),
                "Price (£)": st.column_config.NumberColumn(
                    "Price (£)",
                    format="£%.2f",
                    width="small"
                ),
                "Rating": st.column_config.NumberColumn(
                    "Rating ⭐",
                    format="%.0f/5",
                    width="small"
                ),
                "Availability": st.column_config.TextColumn(
                    "Availability",
                    width="small"
                ),
                "Product Link": st.column_config.LinkColumn(
                    "Product Link",
                    width="small"
                )
            }

            st.dataframe(
                styled_df,
                use_container_width=True,
                height=520,
                hide_index=True,
                column_config=column_settings
            )

        else:

            st.warning("No products match your search or price filter.")

    else:

        st.info("No products available. Please run the scraper first.")
# ==========================================
# PRICE HISTORY PAGE
# ==========================================

elif page == "Price History":

    st.markdown(
        '<p class="main-title">Price History</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Track price movements and explore historical product prices.</p>',
        unsafe_allow_html=True
    )

    if not history.empty:

        # PRODUCT SELECTION

        st.markdown("### 📦 Select Product")

        selected_product = st.selectbox(
            "Choose a product to analyse",
            sorted(history["product_name"].dropna().unique()),
            key="history_product"
        )

        selected_history = history[
            history["product_name"] == selected_product
        ].copy()

        # PREPARE DATA

        selected_history["scraped_at"] = pd.to_datetime(
            selected_history["scraped_at"],
            errors="coerce"
        )

        selected_history["price"] = pd.to_numeric(
            selected_history["price"],
            errors="coerce"
        )

        selected_history = (
            selected_history
            .dropna(subset=["scraped_at", "price"])
            .sort_values("scraped_at")
        )

        if not selected_history.empty:

            # PRICE SUMMARY

            latest_price = selected_history.iloc[-1]["price"]
            lowest_price = selected_history["price"].min()
            highest_price = selected_history["price"].max()
            total_records = len(selected_history)

            # PRICE CHANGE CALCULATION

            if total_records >= 2:

                previous_price = selected_history.iloc[-2]["price"]

                price_change = latest_price - previous_price

                if previous_price != 0:
                    change_percentage = (price_change / previous_price) * 100
                else:
                    change_percentage = 0

                if price_change > 0:
                    change_text = f"↑ £{price_change:.2f} ({change_percentage:.2f}%)"
                    change_color = "#DC2626"

                elif price_change < 0:
                    change_text = f"↓ £{abs(price_change):.2f} ({abs(change_percentage):.2f}%)"
                    change_color = "#16A34A"

                else:
                    change_text = "→ No Change"
                    change_color = "#6D28D9"

            else:
                change_text = "Need more records"
                change_color = "#77738B"


            st.markdown("### 📊 Price Summary")

            metrics = [
                ("Latest Price", f"£{latest_price:.2f}", "#4C1D95"),
                ("Lowest Price", f"£{lowest_price:.2f}", "#16A34A"),
                ("Highest Price", f"£{highest_price:.2f}", "#DC2626"),
                ("Price Change", change_text, change_color),
                ("Total Records", f"{total_records:,}", "#4C1D95")
            ]

            columns = st.columns(5)

            for column, metric in zip(columns, metrics):

                with column:

                    st.markdown(f"""
                        <div class="history-card">
                            <div class="history-label">{metric[0]}</div>
                            <div class="history-value"
                                style="color:{metric[2]}; font-size:19px;">
                                {metric[1]}
                            </div>
                        </div>
                    """, unsafe_allow_html=True)

            # PRICE HISTORY GRAPH

            st.markdown(
                '<p class="section-title">Price Movement</p>',
                unsafe_allow_html=True
            )

            history_fig = px.area(
                selected_history,
                x="scraped_at",
                y="price",
                labels={
                    "scraped_at": "Scraped Date",
                    "price": "Price (£)"
                }
            )

            history_fig.update_traces(
                line=dict(
                    color="#6D28D9",
                    width=3
                ),
                fillcolor="rgba(139, 92, 246, 0.13)",
                hovertemplate="Date: %{x|%d %b %Y}<br>Price: £%{y:.2f}<extra></extra>"
            )

            history_fig.add_scatter(
                x=selected_history["scraped_at"],
                y=selected_history["price"],
                mode="lines+markers",
                line=dict(
                    color="#6D28D9",
                    width=3
                ),
                marker=dict(
                    color="#FFFFFF",
                    size=10,
                    line=dict(
                        color="#6D28D9",
                        width=2
                    )
                ),
                showlegend=False,
                hovertemplate="Date: %{x|%d %b %Y}<br>Price: £%{y:.2f}<extra></extra>"
            )

            history_fig.update_layout(
                template="plotly_white",
                height=440,
                margin=dict(l=60, r=30, t=65, b=65),
                plot_bgcolor="#FFFFFF",
                paper_bgcolor="#FFFFFF",
                font=dict(
                    family="Inter",
                    size=13,
                    color="#292044"
                ),
                title=dict(
                    text="Historical Price Trend",
                    font=dict(size=19, color="#292044"),
                    x=0.03
                ),
                xaxis=dict(
                    title="Scraped Date",
                    tickfont=dict(size=12, color="#292044"),
                    gridcolor="#EEEAF5",
                    showgrid=False
                ),
                yaxis=dict(
                    title="Price (£)",
                    tickfont=dict(size=12, color="#292044"),
                    tickprefix="£",
                    gridcolor="#EAE5F2",
                    zeroline=False
                ),
                hoverlabel=dict(
                    bgcolor="#292044",
                    font=dict(color="#FFFFFF", size=12)
                )
            )

            st.plotly_chart(
                history_fig,
                use_container_width=True,
                key="price_history_chart"
            )

            # HISTORY TABLE

            st.markdown(
                '<p class="section-title">Historical Price Records</p>',
                unsafe_allow_html=True
            )

            display_history = selected_history.copy()

            display_history["scraped_at"] = (
                display_history["scraped_at"].dt.strftime("%d %b %Y, %I:%M %p")
            )

            display_history = display_history.rename(columns={
                "product_name": "Product Name",
                "price": "Price (£)",
                "scraped_at": "Scraped Date"
            })

            st.dataframe(
                display_history,
                use_container_width=True,
                height=280,
                hide_index=True
            )

        else:

            st.info("No valid price records available for this product.")

    else:

        st.info("No price history available yet. Run the scraper and database update first.")

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    '<div class="footer">PricePulse | Smart Product Intelligence System | Built with Python</div>',
    unsafe_allow_html=True
)

