"""
CORD-19 Dataset Analysis
Steps 1-4: Loading, Cleaning, Analysis, and Visualization
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import os
import warnings
warnings.filterwarnings('ignore')

# ============================================================
# STEP 1: DATA LOADING & EXPLORATION
# ============================================================
print("\n" + "="*60)
print("STEP 1: DATA LOADING & EXPLORATION")
print("="*60)

# Load the dataset
print("Loading metadata.csv...")
df = pd.read_csv('metadata.csv')

# If file is huge, sample first 50K rows for speed
if len(df) > 1000000:
    print(f"Dataset has {len(df)} rows. Sampling first 50,000 for speed...")
    df = df.head(50000)

# Print basic information
print("\n=== DATASET SHAPE ===")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

print("\n=== DATASET INFO ===")
print(df.info())

print("\n=== FIRST 5 ROWS ===")
print(df.head(5))

print("\n=== DATA TYPES ===")
print(df.dtypes)

print("\n=== NULL COUNTS FOR KEY COLUMNS ===")
key_columns = ['title', 'abstract', 'publish_time', 'journal']
for col in key_columns:
    if col in df.columns:
        null_count = df[col].isnull().sum()
        null_percent = (null_count / len(df)) * 100
        print(f"{col}: {null_count} nulls ({null_percent:.2f}%)")
    else:
        print(f"{col}: Column not found in dataset")

print("\n=== BASIC STATISTICS FOR NUMERIC COLUMNS ===")
print(df.describe())

print("\n✓ Step 1 Complete!")


# ============================================================
# STEP 2: CLEANING & PREPARATION
# ============================================================
print("\n" + "="*60)
print("STEP 2: CLEANING & PREPARATION")
print("="*60)

print(f"\n=== INITIAL SHAPE ===")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

# Store initial row count
initial_rows = len(df)

# Drop rows missing title or abstract
print("\n=== CLEANING: Dropping rows with missing title or abstract ===")
df_cleaned = df.dropna(subset=['title', 'abstract'])

rows_after_drop = len(df_cleaned)
percent_kept = (rows_after_drop / initial_rows) * 100

print(f"Rows before: {initial_rows}")
print(f"Rows after: {rows_after_drop}")
print(f"Percentage kept: {percent_kept:.2f}%")

if percent_kept < 80:
    print(f"⚠ Warning: Kept only {percent_kept:.2f}% of data (target: >80%)")
else:
    print(f"✓ Kept {percent_kept:.2f}% of data (target met)")

# Convert publish_time to datetime
print("\n=== CONVERTING PUBLISH_TIME TO DATETIME ===")
df_cleaned['publish_time'] = pd.to_datetime(df_cleaned['publish_time'], errors='coerce')

# Add year column
print("Adding year column...")
df_cleaned['year'] = df_cleaned['publish_time'].dt.year
df_cleaned['year'] = df_cleaned['year'].fillna(0).astype(int)

# Filter to years 2019-2022
print("\n=== FILTERING TO YEARS 2019-2022 ===")
rows_before_filter = len(df_cleaned)
df_cleaned = df_cleaned[df_cleaned['year'].between(2019, 2022)]
rows_after_filter = len(df_cleaned)

print(f"Rows before year filter: {rows_before_filter}")
print(f"Rows after year filter: {rows_after_filter}")
print(f"Rows removed: {rows_before_filter - rows_after_filter}")

# Add abstract_word_count column
print("\n=== ADDING ABSTRACT WORD COUNT ===")
def count_words(text):
    """Count words in text, return 0 if null"""
    if pd.isnull(text):
        return 0
    return len(str(text).split())

df_cleaned['abstract_word_count'] = df_cleaned['abstract'].apply(count_words)

# Save cleaned dataset
print("\n=== SAVING CLEANED DATA ===")
df_cleaned.to_csv('cleaned_metadata.csv', index=False)
print("✓ Saved to: cleaned_metadata.csv")

# Summary statistics
print("\n=== SUMMARY ===")
print(f"Initial rows: {initial_rows}")
print(f"Final rows: {len(df_cleaned)}")
print(f"Percentage of original data: {(len(df_cleaned) / initial_rows) * 100:.2f}%")

# Test: Show sample of new columns
print("\n=== SAMPLE OF NEW COLUMNS ===")
print(df_cleaned[['title', 'publish_time', 'year', 'abstract_word_count']].head(10))

print("\n✓ Step 2 Complete!")


# ============================================================
# STEP 3: ANALYSIS
# ============================================================
print("\n" + "="*60)
print("STEP 3: ANALYSIS")
print("="*60)

# 1. Publications by year
print("\n=== PUBLICATIONS BY YEAR ===")
year_counts = df_cleaned['year'].value_counts().sort_index()
print(year_counts)

# 2. Top 10 journals
print("\n=== TOP 10 JOURNALS ===")
top_journals = df_cleaned['journal'].value_counts().head(10)
print(top_journals)

# 3. Top 20 title words
print("\n=== TOP 20 TITLE WORDS ===")

# Define stopwords
stopwords = ['the', 'and', 'of', 'to', 'in', 'a', 'for', 'on', 'with', 
             'by', 'is', 'are', 'or', 'an', 'as', 'at', 'be', 'this', 
             'that', 'from']

# Process titles
all_titles = ' '.join(df_cleaned['title'].dropna().astype(str).tolist())
words = all_titles.lower().split()
filtered_words = [word for word in words 
                  if word not in stopwords and len(word) >= 4]

word_counts = Counter(filtered_words)
top_20_words = dict(word_counts.most_common(20))

print("Top 20 words:")
for i, (word, count) in enumerate(top_20_words.items(), 1):
    print(f"{i}. {word}: {count}")

print("\n✓ Step 3 Complete!")


# ============================================================
# STEP 4: VISUALIZATIONS
# ============================================================
print("\n" + "="*60)
print("STEP 4: VISUALIZATIONS")
print("="*60)

# Create images directory
os.makedirs('images', exist_ok=True)

# Set style
sns.set_style("whitegrid")

# 1. Publications by Year
print("\n=== Creating Plot 1: Publications Over Time ===")
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(year_counts.index, year_counts.values, marker='o', linewidth=2, markersize=8)
ax.bar(year_counts.index, year_counts.values, alpha=0.3)
ax.set_xlabel('Year', fontsize=12)
ax.set_ylabel('Number of Publications', fontsize=12)
ax.set_title('Publications Over Time', fontsize=14, fontweight='bold')
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('images/publications_over_time.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ Saved: images/publications_over_time.png")

# 2. Top 10 Journals
print("\n=== Creating Plot 2: Top Journals ===")
fig, ax = plt.subplots(figsize=(10, 6))
sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax, palette='viridis')
ax.set_xlabel('Number of Publications', fontsize=12)
ax.set_ylabel('Journal', fontsize=12)
ax.set_title('Top Journals', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('images/top_journals.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ Saved: images/top_journals.png")

# 3. Top 20 Title Words
print("\n=== Creating Plot 3: Common Title Words ===")
fig, ax = plt.subplots(figsize=(12, 6))
words_list = list(top_20_words.keys())
counts_list = list(top_20_words.values())
ax.bar(range(len(words_list)), counts_list, color='steelblue')
ax.set_xticks(range(len(words_list)))
ax.set_xticklabels(words_list, rotation=45, ha='right')
ax.set_xlabel('Words', fontsize=12)
ax.set_ylabel('Frequency', fontsize=12)
ax.set_title('Common Title Words', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('images/common_title_words.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ Saved: images/common_title_words.png")

# 4. Top 5 Sources (Pie Chart)
print("\n=== Creating Plot 4: Top Sources ===")
source_cols = [col for col in df_cleaned.columns if 'source' in col.lower()]
if source_cols:
    source_col = source_cols[0]
    top_sources = df_cleaned[source_col].value_counts().head(5)
    
    fig, ax = plt.subplots(figsize=(10, 8))
    ax.pie(top_sources.values, labels=top_sources.index, autopct='%1.1f%%',
           startangle=90, textprops={'fontsize': 10})
    ax.set_title('Top 5 Sources', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('images/top_sources.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Saved: images/top_sources.png")
else:
    print("⚠ No source column found, skipping pie chart")

# Summary
print("\n" + "="*60)
print("✓ ALL STEPS COMPLETE!")
print("="*60)
print("\nGenerated files:")
print("  - cleaned_metadata.csv")
print("  - images/publications_over_time.png")
print("  - images/top_journals.png")
print("  - images/common_title_words.png")
print("  - images/top_sources.png")
print("\nNext: Run Streamlit app with: streamlit run app.py")