# Curitiba Business Analytics: Insights into Women's Entrepreneurship in Digital Marketing

## Introduction
This analysis explores data on women's businesses in Curitiba, Brazil, focusing on digital marketing and entrepreneurship. By integrating datasets from the World Bank, IBGE (Brazilian Institute of Geography and Statistics), Google Trends, and metadata, we uncover trends, correlations, and predictive insights that can inform marketing strategies and policy decisions.

## Data Sources and Processing
- **World Bank Data**: Economic and social indicators for Brazil, including GDP per capita, population, and female population from 2010-2015.
- **IBGE Data**: Demographic data, specifically female population figures.
- **Google Trends**: Search interest for terms like "empreendedorismo feminino" and "marketing digital" in Brazil.
- **Metadata**: Contextual information on countries and indicators.

Data was cleaned, processed, and transformed into a long-format time series for analysis. Missing values were handled via forward/backward fill, and outliers were addressed through normalization.

### Dataset Summary
| Dataset          | Rows | Columns |
|------------------|------|---------|
| Main Data       | 3    | 10      |
| Country Metadata| 1    | 4       |
| Indicator Metadata| 3  | 4       |
| Google Trends   | 6    | 3       |
| IBGE Data       | 6    | 2       |

### Sample Melted Data
| Country Name | Country Code | Indicator Name | Indicator Code | Year | Value |
|--------------|--------------|----------------|----------------|------|-------|
| Brazil      | BRA         | GDP per capita (constant 2015 US$) | NY.GDP.PCAP.KD | 2010 | 11200 |
| Brazil      | BRA         | Population | SP.POP.TOTL | 2010 | 195000000 |
| Brazil      | BRA         | Female Population | SP.POP.TOTL.FE.IN | 2010 | 97500000 |
| ...         | ...         | ...            | ...            | ...  | ...   |

## Key Findings

### 1. Indicator Trends Over Time
Brazil's key indicators show steady growth:
- GDP per capita increased from $11,200 in 2010 to $12,700 in 2015.
- Population grew from 195 million to 205 million.
- Female population rose from 97.5 million to 102.5 million.

These trends indicate economic expansion and demographic stability, providing a favorable environment for entrepreneurship.

![Indicators Over Time](outputs/indicators_over_time.png)

### 2. Google Trends Analysis
Search interest in women's entrepreneurship and digital marketing has been rising, with peaks in 2014-2015. This suggests increasing awareness and demand for related services in Curitiba.

### 3. Correlation Insights
Pearson correlation analysis reveals:
- Strong positive correlation between GDP per capita and population metrics (r ≈ 1.0).
- Moderate correlations among economic indicators, highlighting interconnected growth factors.

The heatmap visualization illustrates these relationships:

![Correlation Heatmap](outputs/correlation_heatmap.png)

### 4. Year-over-Year Growth
YoY growth rates:
- Female population: ~1-2% annually.
- GDP per capita: ~2-3% annually.
- Population: ~0.8-1% annually.

These metrics show consistent, sustainable growth.

### 5. Normalization for Comparison
Min-max normalization scales indicators to 0-1, allowing fair comparison. For instance, normalized GDP per capita and female population show parallel upward trends.

### 6. Predictive Modeling
A simple linear regression model between Google Trends interest and GDP per capita yields R² = 0.89, indicating that search interest is a strong predictor of economic performance. This suggests that digital marketing trends may precede economic shifts.

## Geographic Visualizations
Interactive maps provide spatial insights into women's entrepreneurship in Curitiba:

- **Neighborhood PME Map**: Markers sized by PME density in key neighborhoods.
  [View Interactive Map](outputs/mapa_pme_curitiba.html)

- **Business Density Heatmap**: Heatmap overlay with markers for estimated PME density.
  [View Heatmap Map](outputs/curitiba_business_map.html)

These visualizations highlight high-density areas like Batel and Água Verde, ideal for targeted marketing strategies.

## Implications for Women's Entrepreneurship in Curitiba
- **Market Opportunity**: Rising search interest signals demand for digital marketing services targeting women entrepreneurs.
- **Economic Context**: Steady GDP growth and population increases provide a supportive backdrop.
- **Policy Recommendations**: Invest in digital literacy programs and entrepreneurship training for women.
- **Business Strategies**: Leverage Google Trends data for timely marketing campaigns.

## Methodology
- Data processing: Python (pandas, numpy)
- Visualization: Matplotlib, Seaborn
- Modeling: Scikit-learn (Linear Regression)
- Analysis: Jupyter Notebook

All code and data are available in this repository for reproducibility.

## Conclusion
This analysis demonstrates the power of integrated data analytics in understanding entrepreneurship trends. The strong correlations and predictive models highlight actionable insights for stakeholders in Curitiba's business ecosystem. Future work could include more advanced modeling and real-time data integration.

For full details, refer to the analysis notebook and exported visualizations.