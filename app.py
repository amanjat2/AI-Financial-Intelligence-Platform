import streamlit as st
import joblib
import pandas as pd

from database.db import (
    save_prediction,
    get_prediction_history
)

# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(
    page_title="AI Financial Intelligence Platform",
    page_icon="💰",
    layout="wide"
)

# =====================================
# LOAD MODELS
# =====================================

@st.cache_resource
def load_models():
    model = joblib.load(
        "models/trained_models/expense_classifier.pkl"
    )

    vectorizer = joblib.load(
        "models/trained_models/tfidf_vectorizer.pkl"
    )

    savings_model = joblib.load(
        "models/trained_models/savings_predictor.pkl"
    )

    kmeans_model = joblib.load(
    "models/trained_models/kmeans_model.pkl"
    )

    scaler = joblib.load(
    "models/trained_models/scaler.pkl"
    )

    return model, vectorizer, savings_model, kmeans_model, scaler

model, vectorizer, savings_model, kmeans_model, scaler = load_models()

# =====================================
# SIDEBAR NAVIGATION
# =====================================

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "📊 Expense Category Predictor",
        "💰 Savings Predictor",
        "❤️ Financial Health Score",
        "📈 Spending Pattern Analysis",
        "💡 Recommendation Engine",
        "🗄 Prediction History"
    ]
)

# =====================================
# HOME PAGE
# =====================================

if page == "🏠 Home":

    st.title("💰 AI Financial Intelligence Platform")

    st.markdown("""
    Welcome to the AI Financial Intelligence Platform.

    ### Features

    ✅ Expense Category Prediction

    ✅ Savings Prediction

    ✅ Financial Health Score

    ✅ Spending Pattern Analysis

    ✅ Recommendation Engine
    """)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Models Built", "5")

    with col2:
        st.metric("Dataset Size", "20,000")

    with col3:
        st.metric("Project Status", "Active")

# =====================================
# EXPENSE CATEGORY PAGE
# =====================================

elif page == "📊 Expense Category Predictor":

    st.title("📊 Expense Category Predictor")

    st.write(
        "Enter a transaction description and predict its category."
    )

    transaction = st.text_input(
        "Transaction Description",
        placeholder="Example: Cold coffee at cafe"
    )

    if st.button("Predict Category"):

        if transaction.strip() == "":
            st.warning(
                "Please enter a transaction description."
            )

        else:

            vector = vectorizer.transform(
                [transaction]
            )

            prediction = model.predict(
                vector
            )[0]

            st.success(
                f"Predicted Category: {prediction}"
            )

            st.balloons()

# =====================================
# SAVINGS PREDICTOR
# =====================================

elif page == "💰 Savings Predictor":

    st.title("💰 Savings Predictor")

    st.write("Enter your monthly income and expenses.")

    col1, col2 = st.columns(2)

    with col1:

        income = st.number_input("💵 Income (₹)", 0.0, value=80000.0, step=1000.0)

        rent = st.number_input("🏠 Rent (₹)", 0.0, value=12000.0, step=500.0)

        groceries = st.number_input("🛒 Groceries (₹)", 0.0, value=6000.0, step=500.0)

        transport = st.number_input("🚕 Transport (₹)", 0.0, value=3000.0, step=500.0)

        entertainment = st.number_input("🎬 Entertainment (₹)", 0.0, value=2500.0, step=500.0)

        healthcare = st.number_input("🏥 Healthcare (₹)", 0.0, value=1500.0, step=500.0)

    with col2:

        utilities = st.number_input("💡 Utilities (₹)", 0.0, value=2000.0, step=500.0)

        education = st.number_input("🎓 Education (₹)", 0.0, value=3000.0, step=500.0)

        loan = st.number_input("🏦 Loan Repayment (₹)", 0.0, value=2000.0, step=500.0)

        insurance = st.number_input("🛡️ Insurance (₹)", 0.0, value=1000.0, step=500.0)

        eating_out = st.number_input("🍕 Eating Out (₹)", 0.0, value=500.0, step=100.0)

        miscellaneous = st.number_input("📦 Miscellaneous (₹)", 0.0, value=500.0, step=100.0)

    if st.button("Predict Savings"):

        sample = [[
            income,
            rent,
            groceries,
            transport,
            entertainment,
            healthcare,
            utilities,
            education,
            loan,
            insurance,
            eating_out,
            miscellaneous
        ]]

        prediction = savings_model.predict(sample)[0]

        total_expense = (
            rent + groceries + transport +
            entertainment + healthcare +
            utilities + education +
            loan + insurance +
            eating_out + miscellaneous
        )

        savings_ratio = (prediction / income) * 100 if income > 0 else 0

        st.divider()

        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric("Total Expenses", f"₹ {total_expense:,.0f}")

        with c2:
            st.metric("Predicted Savings", f"₹ {prediction:,.0f}")

        with c3:
            st.metric("Savings Ratio", f"{savings_ratio:.2f}%")

        st.success("Prediction completed successfully! 🎉")

# =====================================
# FINANCIAL HEALTH SCORE
# =====================================

elif page == "❤️ Financial Health Score":

    st.title("❤️ Financial Health Score")

    st.write("Evaluate your overall financial health.")

    col1, col2 = st.columns(2)

    with col1:

        income = st.number_input(
            "Monthly Income (₹)",
            min_value=0.0,
            value=80000.0,
            step=1000.0,
            key="fh_income"
        )

        expense = st.number_input(
            "Monthly Expense (₹)",
            min_value=0.0,
            value=50000.0,
            step=1000.0,
            key="fh_expense"
        )

    with col2:

        savings = st.number_input(
            "Monthly Savings (₹)",
            min_value=0.0,
            value=20000.0,
            step=1000.0,
            key="fh_savings"
        )

    if st.button("Calculate Financial Health"):

        savings_ratio = savings / income if income > 0 else 0
        expense_ratio = expense / income if income > 0 else 0

        # Health Score
        health_score = (
            savings_ratio * 70 +
            (1 - expense_ratio) * 30
        ) * 100

        # Health Category
        if health_score >= 80:
            category = "🟢 Excellent"

        elif health_score >= 60:
            category = "🟡 Good"

        elif health_score >= 40:
            category = "🟠 Average"

        else:
            category = "🔴 Poor"

        st.divider()

        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric("Savings Ratio", f"{savings_ratio*100:.2f}%")

        with c2:
            st.metric("Expense Ratio", f"{expense_ratio*100:.2f}%")

        with c3:
            st.metric("Health Score", f"{health_score:.2f}")

        st.progress(min(health_score / 100, 1.0))

        st.success(f"Financial Health: {category}")

# =====================================
# SPENDING PATTERN ANALYSIS
# =====================================

elif page == "📈 Spending Pattern Analysis":

    st.title("📈 Spending Pattern Analysis")

    st.write("Analyze your spending behavior using AI Clustering.")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        income = st.number_input(
            "💵 Monthly Income (₹)",
            min_value=0.0,
            value=80000.0,
            step=1000.0,
            key="cluster_income"
        )

        expense = st.number_input(
            "💳 Monthly Expense (₹)",
            min_value=0.0,
            value=50000.0,
            step=1000.0,
            key="cluster_expense"
        )

    with col2:

        savings = st.number_input(
            "💰 Monthly Savings (₹)",
            min_value=0.0,
            value=20000.0,
            step=1000.0,
            key="cluster_savings"
        )

    st.divider()

    if st.button("Analyze Spending Pattern"):

        # Financial Health Score
        savings_ratio = savings / income if income > 0 else 0
        expense_ratio = expense / income if income > 0 else 0

        financial_health_score = (
            (savings_ratio * 70) +
            ((1 - expense_ratio) * 30)
        ) * 100

        # Features in SAME ORDER as training
        sample = [[
            income,
            savings,
            expense,
            financial_health_score
        ]]

        # Scaling
        sample_scaled = scaler.transform(sample)

        # Prediction
        cluster = kmeans_model.predict(sample_scaled)[0]

        # Cluster Labels
        cluster_names = {
            0: "💸 Low Saver",
            1: "⚖ Moderate Saver",
            2: "👑 High Income Customer",
            3: "🏆 Smart Saver"
        }

        st.divider()

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Financial Health Score",
                f"{financial_health_score:.2f}"
            )

        with col2:
            st.metric(
                "Cluster",
                cluster
            )

        with col3:
            st.metric(
                "Customer Segment",
                cluster_names[cluster]
            )

        st.progress(min(financial_health_score / 100, 1.0))

        if cluster == 0:

            st.error(
                """
                High spending with low savings.

                • Reduce unnecessary expenses.
                • Track monthly spending.
                • Increase emergency savings.
                """
            )

        elif cluster == 1:

            st.warning(
                """
                Moderate financial performance.

                • Increase savings rate.
                • Control discretionary spending.
                • Follow a monthly budget.
                """
            )

        elif cluster == 2:

            st.info(
                """
                High income customer.

                • Invest surplus income.
                • Diversify investments.
                • Continue disciplined financial planning.
                """
            )

        elif cluster == 3:

            st.success(
                """
                Excellent financial discipline.

                • Maintain current saving habits.
                • Invest for long-term wealth.
                • Review goals periodically.
                """
            )

# ==========================================
# RECOMMENDATION ENGINE
# ==========================================

# ==========================================
# RECOMMENDATION ENGINE
# ==========================================

elif page == "💡 Recommendation Engine":

    st.title("💡 AI Financial Recommendation Engine")

    st.write(
        "Get personalized financial recommendations based on your financial profile."
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        income = st.number_input(
            "Monthly Income (₹)",
            0.0,
            value=80000.0,
            step=1000.0,
            key="rec_income"
        )

        expense = st.number_input(
            "Monthly Expense (₹)",
            0.0,
            value=50000.0,
            step=1000.0,
            key="rec_expense"
        )

    with col2:

        savings = st.number_input(
            "Monthly Savings (₹)",
            0.0,
            value=20000.0,
            step=1000.0,
            key="rec_savings"
        )

    st.divider()

    if st.button("Generate Recommendation"):

        # ===========================
        # CALCULATIONS
        # ===========================

        savings_ratio = savings / income if income > 0 else 0

        expense_ratio = expense / income if income > 0 else 0

        financial_health_score = (
            savings_ratio * 70 +
            (1 - expense_ratio) * 30
        ) * 100

        # ===========================
        # FINANCIAL SUMMARY
        # ===========================

        st.subheader("📊 Financial Summary")

        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric("Income", f"₹ {income:,.0f}")

        with c2:
            st.metric("Expense", f"₹ {expense:,.0f}")

        with c3:
            st.metric("Savings", f"₹ {savings:,.0f}")

        st.divider()

        # ===========================
        # SAVINGS ANALYSIS
        # ===========================

        st.subheader("💰 Savings Analysis")

        if savings_ratio < 0.10:

            st.error(
                "Increase your monthly savings. Aim to save at least 20% of your income."
            )

            recommendation = "Increase savings and reduce unnecessary expenses."

        elif savings_ratio < 0.20:

            st.warning(
                "Savings are moderate. Increasing your savings rate will improve financial stability."
            )

            recommendation = "Increase savings and start investing."

        else:

            st.success(
                "Excellent savings habit. Continue maintaining your current savings rate."
            )

            recommendation = "Excellent savings habit. Continue investing."

        # ===========================
        # EXPENSE ANALYSIS
        # ===========================

        st.subheader("💳 Expense Analysis")

        if expense_ratio > 0.80:

            st.error(
                "Expenses are very high. Prepare a monthly budget."
            )

            spending_cluster = "High Spender"

        elif expense_ratio > 0.70:

            st.warning(
                "Monitor expenses carefully."
            )

            spending_cluster = "Moderate Spender"

        else:

            st.success(
                "Expenses are under control."
            )

            spending_cluster = "Smart Spender"

        # ===========================
        # FINANCIAL HEALTH
        # ===========================

        st.subheader("❤️ Financial Health")

        if financial_health_score >= 80:

            health_category = "Excellent"

            st.success(
                "Excellent Financial Health."
            )

        elif financial_health_score >= 60:

            health_category = "Good"

            st.info(
                "Good Financial Health."
            )

        elif financial_health_score >= 40:

            health_category = "Average"

            st.warning(
                "Average Financial Health."
            )

        else:

            health_category = "Poor"

            st.error(
                "Poor Financial Health."
            )

        st.metric(
            "Financial Health Score",
            f"{financial_health_score:.2f}"
        )

        st.progress(
            min(financial_health_score / 100, 1.0)
        )

        # ===========================
        # SAVE TO MYSQL
        # ===========================

        try:

            save_prediction(

                transaction_text="Recommendation Engine",

                predicted_category=health_category,

                income=float(income),

                expense=float(expense),

                savings=float(savings),

                financial_health_score=float(
                    financial_health_score
                ),

                spending_cluster=spending_cluster,

                recommendation=recommendation

            )

            st.success(
                "✅ Prediction saved successfully in MySQL."
            )

        except Exception as e:

            st.error(
                f"Database Error : {e}"
            )

        st.balloons()
# ==========================================
# PREDICTION HISTORY
# ==========================================

elif page == "🗄 Prediction History":

    st.title("🗄 Prediction History")

    rows, columns = get_prediction_history()

    df = pd.DataFrame(rows, columns=columns)

    if df.empty:

        st.warning("No prediction history available.")

    else:

        st.subheader("📊 Dashboard Summary")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "Total Predictions",
                len(df)
            )

        with col2:

            avg_income = df["income"].fillna(0).mean()

            st.metric(
                "Average Income",
                f"₹ {avg_income:,.0f}"
            )

        with col3:

            avg_savings = df["savings"].fillna(0).mean()

            st.metric(
                "Average Savings",
                f"₹ {avg_savings:,.0f}"
            )

        with col4:

            avg_health = df["financial_health_score"].fillna(0).mean()

            st.metric(
                "Average Health Score",
                f"{avg_health:.2f}"
            )

        st.divider()

        # ==============================
        # SEARCH
        # ==============================

        search = st.text_input(
            "🔍 Search Recommendation"
        )

        if search != "":

            df = df[
                df["recommendation"]
                .fillna("")
                .str.contains(search, case=False)
            ]

        # ==============================
        # FILTER
        # ==============================

        categories = df["predicted_category"].fillna("Unknown").unique()

        selected = st.multiselect(

            "Filter by Category",

            categories,

            default=categories

        )

        df = df[
            df["predicted_category"].fillna("Unknown").isin(selected)
        ]

        st.divider()

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(

            label="📥 Download CSV",

            data=df.to_csv(index=False),

            file_name="prediction_history.csv",

            mime="text/csv"

        )

        st.success(f"{len(df)} Records Displayed")