# VendorOps: Fintech Vendor Performance Dashboard

VendorOps is a Python and Streamlit dashboard designed to monitor the performance of critical fintech suppliers.

The project simulates how an operations team at a fast-growing fintech company could track vendor performance, identify operational risks, and make data-driven decisions about whether to renew, monitor, renegotiate, or replace suppliers.

## Project Purpose

In a high-growth fintech environment, supplier performance can directly affect customer experience, operational resilience, and cost efficiency.

This dashboard helps answer questions such as:

- Which vendors are creating the most operational risk?
- Which suppliers are breaching SLA expectations?
- Are high-cost vendors delivering enough value?
- Which relationships should be renewed, monitored, renegotiated, or replaced?

## Features

- Vendor scorecard
- SLA compliance tracking
- Monthly cost comparison
- Incident monitoring
- Response time analysis
- Customer impact scoring
- Risk-level classification
- Recommended action for each vendor
- Interactive charts and category filters

## Tools Used

- Python
- pandas
- Streamlit
- Plotly

## Scoring Methodology

The overall vendor score is calculated using a weighted model:

- SLA compliance: 35%
- Response speed: 20%
- Cost efficiency: 15%
- Incident performance: 15%
- Customer impact: 15%

## How to Run This Project

Install the required packages:

```bash
pip install -r requirements.txt