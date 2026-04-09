from flask import Flask, render_template
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

app = Flask(__name__)
@app.route('/')
def home():
    df = pd.read_csv("cleaned_marketing.csv")

    # KPIs
    df['CTR'] = df['Clicks'] / df['Impressions']
    df['Conversion_Rate'] = df['Orders'] / df['Clicks']
    df['CPC'] = df['Mark_Spent'] / df['Clicks']
    df['CPA'] = df['Mark_Spent'] / df['Orders']
    df['ROI'] = (df['Revenue'] - df['Mark_Spent']) / df['Mark_Spent']

    # Overall KPI values (IMPORTANT)
    ctr = df['CTR'].mean()
    conversion_rate = df['Conversion_Rate'].mean()
    cpc = df['CPC'].mean()
    cpa = df['CPA'].mean()
    roi = df['ROI'].mean()

    return render_template("index.html",
                           ctr=round(ctr, 4),
                           conversion_rate=round(conversion_rate, 4),
                           cpc=round(cpc, 2),
                           cpa=round(cpa, 2),
                           roi=round(roi, 2))
    # Group Data
    channel_perf = df.groupby('Category').agg({
        'Revenue': 'sum',
        'Orders': 'sum'
    }).reset_index()

    # Plot 1: Revenue
    plt.figure()
    sns.barplot(x='Category', y='Revenue', hue='Category',
                data=channel_perf, palette='viridis', legend=False)
    plt.xticks(rotation=45)
    plt.title("Revenue by Channel")
    plt.savefig("static/revenue.png")
    plt.close()

    # Plot 2: Orders
    plt.figure()
    sns.barplot(x='Category', y='Orders', hue='Category',
                data=channel_perf, palette='coolwarm', legend=False)
    plt.xticks(rotation=45)
    plt.title("Orders by Channel")
    plt.savefig("static/orders.png")
    plt.close()

    # Plot 3: ROI
    plt.figure()
    sns.boxplot(x=df['ROI'], color='skyblue')
    plt.title("ROI Distribution")
    plt.savefig("static/roi.png")
    plt.close()

    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)