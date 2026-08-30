# SpaceX Falcon 9 First-Stage Landing Prediction

This capstone follows a complete data-science workflow to study one practical question: **can the first stage of a Falcon 9 launch be expected to land successfully?** A successful recovery can materially reduce launch cost, so understanding the conditions associated with landing success is valuable when comparing launch scenarios.

The project combines SpaceX API data, launch-table web scraping, data cleaning, exploratory analysis, SQL, interactive geospatial analysis, a Plotly Dash dashboard, and supervised classification models.

## Main findings

- The cleaned modeling data contains **90 Falcon 9 launches**, with **60 successful landings** and an overall landing-success rate of **66.7%**.
- Landing performance improved sharply over time: the annual average rose from zero in the earliest years to roughly **0.9 by 2019** and remained high in 2020.
- In the modeling dataset, **KSC LC-39A** achieved the highest site success rate at about **77.3%**, closely followed by **VAFB SLC-4E** at about **76.9%**.
- Orbit type, launch site, flight number, payload mass, grid fins, legs, reuse history, and booster block all provide useful predictive context.
- Logistic regression, SVM, decision tree, and K-nearest neighbors each reached **83.33% test accuracy** on the fixed holdout set. The tuned decision tree produced the best cross-validation score (**87.68%**), so it is the strongest selection under the model-selection procedure used here.
- The best-model confusion matrix correctly identifies all 12 successful landings in the test set, but three unsuccessful cases are classified as landings. This means the model is strong at recognizing success but still needs better failure discrimination.

## Repository guide

| Area | File | Purpose |
|---|---|---|
| API collection | [`jupyter-labs-spacex-data-collection-api.ipynb`](notebooks/jupyter-labs-spacex-data-collection-api.ipynb) | Collect and normalize launch records from the SpaceX REST API |
| Web scraping | [`jupyter-labs-webscraping.ipynb`](notebooks/jupyter-labs-webscraping.ipynb) | Extract historical launch-table records with BeautifulSoup |
| Data wrangling | [`labs-jupyter-spacex-Data-wrangling.ipynb`](notebooks/labs-jupyter-spacex-Data-wrangling.ipynb) | Clean outcomes and construct the binary landing label |
| Visual EDA | [`edadataviz.ipynb`](notebooks/edadataviz.ipynb) | Explore launch sites, payloads, orbits, and yearly trends |
| SQL EDA | [`jupyter-labs-eda-sql-coursera_sqllite.ipynb`](notebooks/jupyter-labs-eda-sql-coursera_sqllite.ipynb) | Answer the required launch, payload, booster, and outcome queries |
| Folium | [`lab_jupyter_launch_site_location.ipynb`](notebooks/lab_jupyter_launch_site_location.ipynb) | Map launch sites, landing outcomes, clusters, and proximity lines |
| Dashboard | [`spacex_dash_app.py`](dashboard/spacex_dash_app.py) | Interactive launch-site dropdown, payload slider, pie chart, and scatter plot |
| Machine learning | [`SpaceX_Machine_Learning_Prediction_Part_5.ipynb`](notebooks/SpaceX_Machine_Learning_Prediction_Part_5.ipynb) | Standardize features, tune four classifiers, and compare test performance |

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

To run the dashboard:

```bash
cd dashboard
python spacex_dash_app.py
```

Then open `http://127.0.0.1:8050`.

## Deliverables

- [`Data_Science_Capstone_Project_Report.pdf`](report/Data_Science_Capstone_Project_Report.pdf)
- [`Data_Science_Capstone_Project_Report.pptx`](report/Data_Science_Capstone_Project_Report.pptx)
- [`spacex_launch_site_map.html`](maps/spacex_launch_site_map.html)

## Notes on interpretation

The project is an educational analysis of the supplied course datasets. The sample is small, and the reported holdout result comes from one fixed train/test split. Accuracy should therefore be read as evidence within this dataset, not as a production guarantee for future missions.

