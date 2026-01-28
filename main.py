import pandas as pd

def process_with_pandas(input_file, output_file):
    # Since CSV file have no headers, so we will label them manually
    df = pd.read_csv(input_file, header=None, names=['order_id', 'product', 'price', 'country'])

    # Next we will remove quotes and dollar signs
    df['product'] = df['product'].str.replace('"', '', regex=False).str.strip()
    df['price'] = df['price'].str.replace('$', '', regex=False).str.strip()

    # Convert the price to a number. If it is not number like text, it becomes 'NaN' (Not a Number)
    df['price_usd'] = pd.to_numeric(df['price'], errors='coerce')
    
    # Remove any rows that don't have a valid price
    df = df.dropna(subset=['price_usd'])

    # Remove the duplicates based on product name and price
    df = df.drop_duplicates(subset=['product', 'price_usd'])

    # Exchange currency values from USD to INR
    df['price_inr'] = (df['price_usd'] * 83).round(2)

    # Choose the columns we want and save it to a JSON file
    output_cols = ['order_id', 'product', 'price_usd', 'price_inr', 'country']
    df[output_cols].to_json(output_file, orient='records', indent=4)

if __name__ == "__main__":
    process_with_pandas('sales.csv', 'clean_sales.json')
    print("Check clean_sales.json for the results.")