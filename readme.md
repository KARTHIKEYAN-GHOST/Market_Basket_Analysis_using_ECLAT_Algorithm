# Market Basket Analysis using the ECLAT Algorithm

This project uses the `pyECLAT` package to mine frequent itemsets from a retail transaction dataset. ECLAT represents item occurrences using transaction-index sets and evaluates itemset support.

## Dataset

The repository includes `Market_Basket_Optimisation.csv`. The script reads it without a header (`header=None`) and passes the resulting DataFrame to `ECLAT`.

## Workflow

1. Load the transaction CSV with pandas.
2. Create an `ECLAT` instance with verbose output enabled.
3. Print the unique items detected by the library.
4. Call `fit` with:
   - `min_support=0.02`
   - `min_combination=1`
   - `max_combination=3`
   - `separator=', '`
5. Print the returned transaction-index information and support values.

## Technology

- Python
- pandas
- NumPy
- Matplotlib (imported in the script but not used in the current workflow)
- pyECLAT

## Run locally

```bash
git clone https://github.com/KARTHIKEYAN-GHOST/Market_Basket_Analysis_using_ECLAT_Algorithm.git
cd Market_Basket_Analysis_using_ECLAT_Algorithm

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install pandas numpy matplotlib pyECLAT
```

The script currently reads `/content/Market_Basket_Optimisation.csv`, a Google Colab path. For local execution, change it to:

```python
df = pd.read_csv("Market_Basket_Optimisation.csv", header=None)
```

Then run:

```bash
python eclat_implementation.py
```

## Output

The library prints frequent combinations and their support values, along with the transaction indexes associated with itemsets.

## Notes

The minimum support and maximum combination size are fixed in the script. Tune them for the dataset and analysis goal. Frequent itemsets show co-occurrence; they do not establish that one product purchase causes another.
