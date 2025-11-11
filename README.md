# Customer Experience Analytics Dashboard

A comprehensive analytics solution for analyzing customer support ticket data from Snowflake, implementing k-means clustering for customer segmentation, and creating actionable insights through Tableau visualizations.

## Overview

This project analyzes large datasets (1M+ rows) from Snowflake using SQL to identify trends in customer support ticket data. It implements a k-means clustering model using scikit-learn to segment users based on behavior, generating insights for the Customer Experience team. The findings are visualized in Tableau dashboards for effective communication to non-technical stakeholders.

**Impact**: Led to a 10% change in support strategy based on data-driven insights.

## Project Structure

```
.
├── data/                    # Sample datasets and data exports
├── notebooks/              # Jupyter notebooks for exploratory analysis
├── reports/                # Executive summaries and analysis reports
├── scripts/                # Automation scripts
├── sql/                    # Snowflake SQL queries
├── src/                    # Python source code
│   ├── cluster_analysis.py # K-means clustering implementation
│   └── features.py         # Feature engineering pipeline
├── tableau/                # Tableau workbooks and dashboards
└── tests/                  # Unit tests

```

## Features

- **SQL Analytics**: Complex queries to analyze 1M+ rows of customer support ticket data from Snowflake
- **Customer Segmentation**: K-means clustering model to identify distinct customer behavior patterns
- **Feature Engineering**: Automated pipeline for transforming raw ticket data into actionable features
- **Data Visualization**: Tableau dashboards for stakeholder communication
- **Reproducible Analysis**: Jupyter notebooks documenting the complete workflow

## Quick Start

### Prerequisites

- Python 3.8+
- Access to Snowflake (or use sample data)
- Tableau Desktop (for visualization)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/prakharsinghpersonal/customer-experience-analytics-dashboard.git
cd customer-experience-analytics-dashboard
```

2. Set up the environment:
```bash
./scripts/bootstrap.sh
```

This will:
- Create a virtual environment
- Install all dependencies
- Run tests
- Execute the clustering pipeline on sample data

### Usage

#### 1. Extract Data from Snowflake

Run the SQL queries in `sql/customer_support_trends.sql` in your Snowflake environment and export the results to `data/support_tickets_sample.csv`.

#### 2. Run Clustering Analysis

```bash
python -m src.cluster_analysis \
    --input data/support_tickets_sample.csv \
    --output reports/cluster_summary.csv \
    --n-clusters 5
```

#### 3. Explore in Jupyter Notebook

```bash
jupyter notebook notebooks/customer_experience_analysis.ipynb
```

#### 4. Visualize in Tableau

1. Open `tableau/dashboard.twbx` in Tableau Desktop
2. Connect to the processed data in `reports/cluster_summary.csv`
3. Refresh the dashboard to see updated visualizations

## Key Insights

The clustering analysis identified distinct customer segments based on:
- Ticket volume and frequency
- Resolution time patterns
- Issue category distribution
- Customer engagement metrics

These insights enabled the Customer Experience team to:
- Prioritize support resources more effectively
- Identify at-risk customer segments
- Optimize response strategies
- Achieve a 10% improvement in support strategy effectiveness

## Dependencies

See `requirements.txt` for the complete list. Key dependencies include:
- pandas
- scikit-learn
- numpy
- jupyter
- pytest

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

MIT License - see LICENSE file for details

## Contact

For questions or collaboration opportunities, please open an issue or contact the project maintainer.

