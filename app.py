import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

st.set_page_config(
    page_title="EE-765: Weibull distribution explorer",
    layout="wide")

st.title("Interactive Weibull Distribution Explorer")
st.markdown("""
Welcome to the Weibull Distribution Explorer!
This tool helps you visualize the core functions of the Weibull distribution by interactively adjusting its parameters.
- **Alpha (α):** The scale parameter. It stretches or compresses the distribution.
- **Beta (β):** The shape parameter. It influences the shape of the curve and the failure rate behavior.
""")

st.sidebar.header("Distribution Parameters")

alpha = st.sidebar.slider(
    'Alpha (α) - Scale Parameter',
    min_value=0.1,
    max_value=10.0,
    value=2.0,
    step=0.1,
    help="Stretches or compresses the distribution along the x-axis."
)

beta = st.sidebar.slider(
    'Beta (β) - Shape Parameter',
    min_value=0.1,
    max_value=10.0,
    value=1.5,
    step=0.1,
    help="Determines the shape of the distribution curve."
)

st.sidebar.markdown("---")
st.sidebar.info("Adjust the sliders to see how the plots change in real-time.")

st.header(f"Weibull Distribution (α = {alpha}, β = {beta})")
st.markdown("- - -")


def weibull_pdf(t, alpha, beta):
    return (beta / alpha) * (t / alpha) ** (beta - 1) * np.exp(-(t / alpha) ** beta)


def weibull_cdf(t, alpha, beta):
    return 1 - np.exp(-(t/alpha)**beta)


def weibull_reliability(t, alpha, beta):
    return np.exp(-(t/alpha)**beta)


def weibull_failure_rate(t, alpha, beta):
    return (beta / alpha) * (t / alpha) ** (beta - 1)


def generate_weibull_data(n, alpha, beta):
    u = np.random.uniform(0, 1, n)
    return alpha * (-np.log(1 - u)) ** (1 / beta)


st.subheader("Generate & Download Sample Data")

col1, col2 = st.columns([2, 2])

with col1:
    n_samples = st.number_input(
        "Number of Samples to Generate",
        min_value=10,
        max_value=10000,
        value=1000,
        step=10,
        help="Specify how many data points you want to generate from the Weibull distribution."
    )

failure_times = generate_weibull_data(n_samples, alpha, beta)
df = pd.DataFrame(failure_times, columns=["Failure Time"])
csv = df.to_csv(index=False).encode('utf-8')

with col2:
    st.write("")
    st.write("")
    st.download_button(
        label="Download Data as CSV",
        data=csv,
        file_name=f'weibull_data_a{alpha}_b{beta}.csv',
        mime='text/csv',
    )

st.markdown("- - -")

t = np.linspace(0.01, 20, 500)

pdf_values = weibull_pdf(t, alpha, beta)
cdf_values = weibull_cdf(t, alpha, beta)
reliability_values = weibull_reliability(t, alpha, beta)
failure_rate_values = weibull_failure_rate(t, alpha, beta)

fig, axs = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Weibull Distribution Functions", fontsize=16)

# PDF
axs[0, 0].plot(t, pdf_values, label='PDF', color='blue')
axs[0, 0].set_title("Probability Density Function")
axs[0, 0].set_xlabel("Time")
axs[0, 0].set_ylabel("Density")
axs[0, 0].grid()
axs[0, 0].legend()

# CDF
axs[0, 1].plot(t, cdf_values, label='CDF', color='orange')
axs[0, 1].set_title("Cumulative Distribution Function")
axs[0, 1].set_xlabel("Time")
axs[0, 1].set_ylabel("Cumulative Probability")
axs[0, 1].grid()
axs[0, 1].legend()

# Reliability
axs[1, 0].plot(t, reliability_values, label='Reliability', color='green')
axs[1, 0].set_title("Reliability Function")
axs[1, 0].set_xlabel("Time")
axs[1, 0].set_ylabel("Reliability")
axs[1, 0].grid()
axs[1, 0].legend()

# Failure Rate
axs[1, 1].plot(t, failure_rate_values, label='Failure Rate', color='red')
axs[1, 1].set_title("Failure Rate Function")
axs[1, 1].set_xlabel("Time")
axs[1, 1].set_ylabel("Failure Rate")
axs[1, 1].grid()
axs[1, 1].legend()

plt.tight_layout(rect=[0, 0.03, 1, 0.95])
st.pyplot(fig)
