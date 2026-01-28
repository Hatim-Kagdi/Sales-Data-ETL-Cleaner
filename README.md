# Project Title: Sales Data ETL Cleaner
**Goal**: A Python-based ETL script that cleans messy CSV sales records, removes duplicates, and converts USD prices to INR for standardized reporting.

## Setup Instructions
1. Clone this repository to your local machine.
2. Ensure you have Python 3.x installed.
3. Install dependencies : pip install -r requirements.txt
4. Run the script : python main.py

## The Logic (How I Thought) 
1. **Approach**: Instead of using the usual CSV module, I went with the Pandas library. Pandas has "vectorized" operations that make string cleaning and currency conversion much faster and easier to read, even if the standard library is lighter.

2. **Data Integrity**  : I used errors='coerce' to implement pd.to_numeric. This makes sure the script doesn't crash if a row contains a typo (for example, "Ten Dollars" instead of "10.00"); instead, it just marks the row as invalid and continues.

3. **Hardest Bug**: Handling triple-nested quotes within the CSV. Standard splitters often misinterpreted """Widget A""" as multiple empty columns or failed to strip the outer layers correctly.

4. **Solution**: Regardless of the number of nested quotes in the text, I successfully sanitized it by using Pandas' built-in string replacement function with.str.replace('\"', '').

## Screenshot 
<img src="./assets/result_ss.JPG" alt="Result">

## Future Improvements
If I had 2 more days, I would:

1. **Dynamic Exchange Rates**: Integrate a real-time Currency API (like ExchangeRate-API) instead of a hardcoded value of 83.

2. **Logging**: Implement the logging module to generate a cleaning_report.log file, detailing exactly which rows were deleted as duplicates.

3. **Unit Testing**: Add a pytest suite to automatically verify the INR math and deduplication logic.