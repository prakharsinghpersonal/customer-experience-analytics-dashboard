# Tableau Dashboards

This directory contains Tableau workbooks and dashboards for visualizing customer experience analytics.

## Files

- `dashboard.twbx`: Main Tableau workbook (excluded from git due to size)
  - Connect to data source: `../reports/cluster_summary.csv`
  - Contains visualizations for:
    - Customer segment distribution
    - Resolution time trends
    - Ticket volume by category
    - Customer journey analysis

## Dashboard Components

### 1. Customer Segmentation Dashboard
- Cluster distribution pie chart
- Segment characteristics comparison
- Customer migration trends

### 2. Resolution Time Analysis
- Average resolution time by segment
- Time series trends
- Priority vs. resolution time correlation

### 3. Ticket Volume Insights
- Volume by category and priority
- Geographic distribution (if available)
- Peak time analysis

## Usage

1. Export clustering results to `../reports/cluster_summary.csv`
2. Open `dashboard.twbx` in Tableau Desktop
3. Update data source connection if needed
4. Refresh all worksheets
5. Publish to Tableau Server for stakeholder access

## Data Refresh

To update dashboards with new data:
1. Run the clustering analysis: `python -m src.cluster_analysis --input data/support_tickets_sample.csv --output reports/cluster_summary.csv`
2. Refresh the Tableau data source
3. Verify all calculations and filters

