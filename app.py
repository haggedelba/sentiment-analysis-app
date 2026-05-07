
import streamlit as st
from textblob import TextBlob
import pandas as pd

# ─── Page Config ───────────────────────────────────────────────
st.set_page_config(
    page_title="Sentiment Analysis",
    page_icon="🎭",
    layout="centered"
)

# ─── Title ─────────────────────────────────────────────────────
st.title("🎭 Sentiment Analysis App")
st.markdown("Analyze the sentiment of any text instantly using **TextBlob**.")
st.divider()

# ─── Tabs ──────────────────────────────────────────────────────
tab1, tab2 = st.tabs(["📝 Single Text", "📋 Bulk Analysis"])

# ══════════════════════════════════════════════════════════════
# TAB 1 — Single Text Analysis
# ══════════════════════════════════════════════════════════════
with tab1:
    text = st.text_area(
        "Enter your text below:",
        placeholder="Type or paste any text here...",
        height=150
    )

    if st.button("🔍 Analyze", use_container_width=True):
        if text.strip():
            blob = TextBlob(text)
            polarity    = blob.sentiment.polarity       # -1 to +1
            subjectivity = blob.sentiment.subjectivity  # 0 to 1

            # Determine label
            if polarity > 0.1:
                label = "Positive 😊"
                color = "green"
                icon  = "✅"
            elif polarity < -0.1:
                label = "Negative 😞"
                color = "red"
                icon  = "❌"
            else:
                label = "Neutral 😐"
                color = "gray"
                icon  = "➖"

            st.divider()
            st.subheader("Results")

            col1, col2, col3 = st.columns(3)
            col1.metric("Sentiment",     label)
            col2.metric("Polarity",      f"{polarity:.2f}",      help="-1 = very negative, +1 = very positive")
            col3.metric("Subjectivity",  f"{subjectivity:.2f}",  help="0 = objective, 1 = subjective")

            # Color-coded result box
            st.markdown(
                f"""
                <div style="
                    background-color: {'#d4edda' if color=='green' else '#f8d7da' if color=='red' else '#e2e3e5'};
                    border-left: 6px solid {'#28a745' if color=='green' else '#dc3545' if color=='red' else '#6c757d'};
                    padding: 16px 20px;
                    border-radius: 8px;
                    margin-top: 12px;
                ">
                    <strong>{icon} {label}</strong><br>
                    <span style="font-size:14px; color:#333;">
                        Polarity: <b>{polarity:.2f}</b> &nbsp;|&nbsp; Subjectivity: <b>{subjectivity:.2f}</b>
                    </span>
                </div>
                """,
                unsafe_allow_html=True
            )

            # Sentence-level breakdown
            sentences = blob.sentences
            if len(sentences) > 1:
                st.divider()
                st.subheader("📊 Sentence-by-Sentence Breakdown")
                rows = []
                for s in sentences:
                    p = s.sentiment.polarity
                    lbl = "Positive 😊" if p > 0.1 else "Negative 😞" if p < -0.1 else "Neutral 😐"
                    rows.append({"Sentence": str(s), "Polarity": round(p, 2), "Sentiment": lbl})
                st.dataframe(pd.DataFrame(rows), use_container_width=True)

        else:
            st.warning("⚠️ Please enter some text first!")

# ══════════════════════════════════════════════════════════════
# TAB 2 — Bulk Analysis
# ══════════════════════════════════════════════════════════════
with tab2:
    st.markdown("Enter **one sentence per line** to analyze multiple texts at once.")
    bulk_text = st.text_area(
        "Bulk input:",
        placeholder="I love this product!\nThis is terrible.\nIt was okay I guess.",
        height=180
    )

    if st.button("🔍 Analyze All", use_container_width=True):
        lines = [l.strip() for l in bulk_text.strip().splitlines() if l.strip()]
        if lines:
            rows = []
            for line in lines:
                blob = TextBlob(line)
                p = blob.sentiment.polarity
                s = blob.sentiment.subjectivity
                lbl = "Positive 😊" if p > 0.1 else "Negative 😞" if p < -0.1 else "Neutral 😐"
                rows.append({"Text": line, "Sentiment": lbl, "Polarity": round(p, 2), "Subjectivity": round(s, 2)})

            df = pd.DataFrame(rows)
            st.divider()
            st.subheader(f"Results for {len(df)} texts")
            st.dataframe(df, use_container_width=True)

            # Summary counts
            counts = df["Sentiment"].value_counts()
            col1, col2, col3 = st.columns(3)
            col1.metric("✅ Positive", counts.get("Positive 😊", 0))
            col2.metric("❌ Negative", counts.get("Negative 😞", 0))
            col3.metric("➖ Neutral",  counts.get("Neutral 😐",  0))

            # Download button
            csv = df.to_csv(index=False).encode("utf-8")
            st.download_button("⬇️ Download Results as CSV", csv, "sentiment_results.csv", "text/csv")
        else:
            st.warning("⚠️ Please enter at least one line of text!")

# ─── Footer ────────────────────────────────────────────────────
st.divider()
st.caption("Built with ❤️ using Streamlit + TextBlob")
