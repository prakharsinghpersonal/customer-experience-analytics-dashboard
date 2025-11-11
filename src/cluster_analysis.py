"""
K-means clustering analysis for customer segmentation.
"""

import pandas as pd
import numpy as np
import argparse
from pathlib import Path
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from src.features import FeatureBuilder


def run_clustering(
    input_path: str,
    output_path: str,
    n_clusters: int = 5,
    random_state: int = 42
) -> pd.DataFrame:
    """
    Run k-means clustering on customer support ticket data.
    
    Args:
        input_path: Path to input CSV file
        output_path: Path to save cluster summary
        n_clusters: Number of clusters to create
        random_state: Random seed for reproducibility
        
    Returns:
        DataFrame with cluster assignments
    """
    # Load data
    df = pd.read_csv(input_path)
    print(f"Loaded {len(df):,} rows from {input_path}")
    
    # Feature engineering
    feature_builder = FeatureBuilder()
    processed_df = feature_builder.transform(df)
    
    # Get numeric features
    numeric_features, _ = feature_builder.feature_lists()
    
    if not numeric_features:
        raise ValueError("No numeric features found. Check your input data.")
    
    # Prepare features for clustering
    X = processed_df[numeric_features].fillna(0)
    
    # Scale features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Run k-means
    print(f"Running k-means with {n_clusters} clusters...")
    kmeans = KMeans(n_clusters=n_clusters, random_state=random_state, n_init='auto')
    cluster_labels = kmeans.fit_predict(X_scaled)
    
    # Add cluster assignments
    processed_df['cluster'] = cluster_labels
    
    # Generate cluster summary
    cluster_summary = processed_df.groupby('cluster')[numeric_features].agg(['mean', 'std']).round(2)
    
    # Save results
    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    processed_df.to_csv(output_path, index=False)
    print(f"Results saved to {output_path}")
    
    # Print summary
    print("\nCluster Summary:")
    print(cluster_summary)
    print(f"\nCluster distribution:")
    print(processed_df['cluster'].value_counts().sort_index())
    
    return processed_df


def main():
    """Command-line interface for clustering analysis."""
    parser = argparse.ArgumentParser(
        description="Run k-means clustering on customer support ticket data"
    )
    parser.add_argument(
        '--input',
        type=str,
        required=True,
        help='Path to input CSV file'
    )
    parser.add_argument(
        '--output',
        type=str,
        required=True,
        help='Path to save cluster results CSV'
    )
    parser.add_argument(
        '--n-clusters',
        type=int,
        default=5,
        help='Number of clusters (default: 5)'
    )
    parser.add_argument(
        '--random-state',
        type=int,
        default=42,
        help='Random seed (default: 42)'
    )
    
    args = parser.parse_args()
    
    run_clustering(
        input_path=args.input,
        output_path=args.output,
        n_clusters=args.n_clusters,
        random_state=args.random_state
    )


if __name__ == '__main__':
    main()

