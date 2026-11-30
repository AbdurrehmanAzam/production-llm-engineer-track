# Sample data for the NumPy and Matplotlib scripts

These two files are **synthetic stand-ins** that make the scripts runnable from a clean clone
(the original files lived on a Windows drive and were never committed).

| File | Used by | Shape |
| --- | --- | --- |
| `random_numbers.txt` | `11_data_loading.py`, `12_boolean_masking.py` | 3 rows of 5 comma-separated integers, all below 100 so they fit `int8` |
| `company_sales_data.csv` | `15_adding_CSV_file.py` | columns `month_number` and `total_profit`, 12 rows |

To use your own data, overwrite the files with files of the same name and layout.
