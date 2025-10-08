# Curitiba Business Analytics

This project focuses on entrepreneurship in digital marketing for women's businesses in Curitiba, Brazil. It leverages AI agents to assist in each development stage, starting with data analysis and visualization using datasets from World Bank, IBGE, Google Trends, and metadata.

## Project Structure
- `data/raw/`: Raw data files (e.g., World Bank CSVs, IBGE Excel, Google Trends).
- `data/processed/`: Processed and cleaned data files.
- `notebooks/`: Jupyter notebooks for analysis (e.g., `analysis.ipynb`).
- `scripts/`: Python scripts for data processing (`data_processing.py`), visualization (`visualization.py`), analysis (`analysis.py`), and tests (`test_data_processing.py`).

## Data Sources
- **World Bank API Data**: Indicators for Brazil (e.g., economic and social metrics) from `API_BRA_DS2_en_csv_v2_1045.csv`.
- **Metadata**: Country and indicator details from `Metadata_Country_API_BRA_DS2_en_csv_v2_1045.csv` and `Metadata_Indicator_API_BRA_DS2_en_csv_v2_1045.csv`.
- **Google Trends**: Search interest data from `multiTimeline.csv`.
- **IBGE Data**: Population or demographic data from `tabela4714.xlsx`.

## Setup
1. Clone the repository.
2. Create a virtual environment: `python -m venv .venv`
3. Activate it: `.venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`

## Usage
1. Place raw data files in `data/raw/`.
2. Run data processing: `python scripts/data_processing.py`
3. Run visualization: `python scripts/visualization.py`
4. Run integrated analysis: `python scripts/analysis.py`
5. Open `notebooks/analysis.ipynb` for detailed analysis and insights.
6. Run tests: `python scripts/test_data_processing.py`

## Key Features
- Automated data cleaning and processing for multiple sources.
- Visualizations for trends in Brazil's indicators, Google search interest, and demographic data.
- Integrated analysis combining datasets for marketing insights in Curitiba.

## Analysis Results

### Data Overview
| Dataset          | Rows | Columns |
|------------------|------|---------|
| Main Data       | 3    | 10      |
| Country Metadata| 1    | 4       |
| Indicator Metadata| 3  | 4       |
| Google Trends   | 6    | 3       |
| IBGE Data       | 6    | 2       |

### Exported Files
- `dataset_summary.csv`: Dataset overview table.
- `melted_sample.csv`: Sample of transformed time series data.
- `analysis_summary.txt`: Text summary of analysis.
- `indicators_over_time.png`: Line chart of indicators.
- `correlation_heatmap.png`: Correlation heatmap.
- `mapa_pme_curitiba.html`: Interactive map of women's PMEs in Curitiba neighborhoods.
- `curitiba_business_map.html`: Heatmap and markers for PMEs density in Curitiba.

### Key Visualizations
- **Indicators Over Time**: Trends of selected economic and social indicators from 2010-2015.
  ![Indicators Over Time](outputs/indicators_over_time.png)

- **Correlation Heatmap**: Pearson correlation between indicators.
  ![Correlation Heatmap](outputs/correlation_heatmap.png)

### Modeling Insights
- Simple linear regression between Google Trends interest and GDP per capita shows strong correlation (R² = 0.89).
- YoY growth calculated for indicators, showing population growth around 1-2% annually.
- Normalized indicators allow fair comparison across different scales.

### Geographic Visualizations
- **PME Neighborhood Map**: Interactive markers for women's PMEs in Curitiba neighborhoods.
- **Business Density Heatmap**: Heatmap with density estimates for entrepreneurship opportunities.

For detailed analysis, see `notebooks/analysis.ipynb` and exported files in `outputs/`.

## Article
Read the full analysis article: [Curitiba Business Analytics: Insights into Women's Entrepreneurship](article.md)

## Contributing
Contributions are welcome. Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.