import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from data_loader import load_data
import os

def analyze_data():
    dfs = load_data()
    
    # Combine dataframes if multiple (assuming men's and women's are separate)
    combined_df = pd.DataFrame()
    for name, df in dfs.items():
        df['source_file'] = name
        combined_df = pd.concat([combined_df, df], ignore_index=True)
    
    print("Combined Data Shape:", combined_df.shape)
    
    # Data Cleaning
    # Convert price to numeric (remove currency symbols if needed)
    # The dataset description says 'price' is the price, 'priceWithCurrency' has currency.
    # Let's check 'price' column type.
    
    if 'price' in combined_df.columns:
        combined_df['price'] = pd.to_numeric(combined_df['price'], errors='coerce')
    
    # Insights
    brand_counts = combined_df['brand'].value_counts().head(10)
    
    # --- Advanced Analysis ---
    
    # 5. Sales Analysis
    # Clean 'sold' column: "1,200 sold" -> 1200
    if 'sold' in combined_df.columns:
        combined_df['sold_clean'] = combined_df['sold'].astype(str).str.replace(r'[^\d]', '', regex=True)
        combined_df['sold_clean'] = pd.to_numeric(combined_df['sold_clean'], errors='coerce').fillna(0)
    else:
        combined_df['sold_clean'] = 0

    # 6. Revenue Estimation
    combined_df['revenue'] = combined_df['price'] * combined_df['sold_clean']
    
    # 7. Type Analysis
    if 'type' in combined_df.columns:
        type_counts = combined_df['type'].value_counts().head(10)
    
    # 8. Title Keywords
    from collections import Counter
    import re
    
    all_titles = " ".join(combined_df['title'].dropna().astype(str))
    words = re.findall(r'\w+', all_titles.lower())
    # Filter out common stop words
    stop_words = set(['for', 'men', 'women', 'oz', 'ml', 'new', 'by', 'de', 'spray', 'the', 'and', 'in', 'of', 'with', 'box', 'toilette', 'parfum', 'eau', 'perfume', 'cologne', 'tester'])
    filtered_words = [w for w in words if w not in stop_words and not w.isdigit()]
    keyword_counts = Counter(filtered_words).most_common(10)

    # --- Save Extended Insights ---
    with open('analysis_output.txt', 'w', encoding='utf-8') as f:
        f.write("--- Insights ---\n")
        f.write("\nTop 10 Brands by Listing Count:\n")
        f.write(brand_counts.to_string())
        f.write("\n\nPrice Statistics:\n")
        f.write(combined_df['price'].describe().to_string())
        
        if 'available' in combined_df.columns:
            f.write("\n\nAvailability Statistics:\n")
            f.write(combined_df['available'].describe().to_string())
            
        if 'itemLocation' in combined_df.columns:
            location_counts = combined_df['itemLocation'].value_counts().head(10)
            f.write("\n\nTop 10 Item Locations:\n")
            f.write(location_counts.to_string())
            
        f.write("\n\n--- Advanced Insights ---\n")
        
        f.write("\nTop 10 Best Selling Brands (by Quantity Sold):\n")
        brand_sales = combined_df.groupby('brand')['sold_clean'].sum().sort_values(ascending=False).head(10)
        f.write(brand_sales.to_string())
        
        f.write("\n\nTop 10 Highest Revenue Brands (Estimated):\n")
        brand_revenue = combined_df.groupby('brand')['revenue'].sum().sort_values(ascending=False).head(10)
        f.write(brand_revenue.to_string())
        
        if 'type' in combined_df.columns:
            f.write("\n\nTop 10 Perfume Types:\n")
            f.write(type_counts.to_string())
            
        f.write("\n\nTop 10 Title Keywords:\n")
        for word, count in keyword_counts:
            f.write(f"{word}: {count}\n")

    # Visualizations
    os.makedirs('plots', exist_ok=True)
    
    # Revenue by Brand
    plt.figure(figsize=(12, 6))
    sns.barplot(x=brand_revenue.values, y=brand_revenue.index)
    plt.title('Top 10 Brands by Estimated Revenue')
    plt.xlabel('Revenue ($)')
    plt.savefig('plots/top_revenue_brands.png')
    plt.close()
    
    # Sales by Brand
    plt.figure(figsize=(12, 6))
    sns.barplot(x=brand_sales.values, y=brand_sales.index)
    plt.title('Top 10 Brands by Quantity Sold')
    plt.xlabel('Units Sold')
    plt.savefig('plots/top_sales_brands.png')
    plt.close()
    
    # Price Distribution
    plt.figure(figsize=(10, 6))
    sns.histplot(combined_df['price'].dropna(), bins=50, kde=True)
    plt.title('Price Distribution of Perfumes')
    plt.xlabel('Price')
    plt.savefig('plots/price_distribution.png')
    plt.close()
    
    # Top Brands
    plt.figure(figsize=(12, 6))
    sns.barplot(x=brand_counts.values, y=brand_counts.index)
    plt.title('Top 10 Perfume Brands by Listings')
    plt.xlabel('Count')
    plt.savefig('plots/top_brands.png')
    plt.close()
    
    return combined_df

if __name__ == "__main__":
    analyze_data()
