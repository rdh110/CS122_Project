# County Health Explorer

CS 122  Project - Fall 2026







Author 1: Huu Tinh Nguyen (Data collection and storage)

Author 2: Ramjot Dhillon (Data analysis and visualization)




Project Description:

Our project will use the CDC PLACES county dataset to compare health estimates across counties. We will focus on five measures: obesity, diabetes, physical inactivity, depression, and short sleep. Users will be able to choose a state and health measure, and the website shows how that county compares to the rest of its state. The program will download the data from the CDC, saves it ina local SQLite database, and creates charts. We will explain missing values and avoid treating county comparisons as proof of cause and effect.

## How to Run
1. Clone the repository:
```bash
git clone https://github.com/rdh110/CS122_Project.git
cd CS122_Project
```

2. Install the required packages:
    `pip install -r requirements.txt`
    (on Mac: `pip3 install -r requirements.txt`)
3. Start the app: `python app.py`
   (on Mac: `python3 app.py`)
4. Open the link shown in the terminal
5. On the **Data Page**, click **Download CDC Data**. The data is not included in the repository, so this is needed once before the Analysis Page can work.
6. Click **Go to the Analysis Page**, choose a state, county, health measure, and estimate type. Then, click **Submit** to view analysis results. Click **Reset** to clear your selections. 

## Project Outline/Plan

- Download the county CSV from the CDC website.
- Check the columns, county IDs, and missing values.
- Save cleaned data in a local SQLite database.
- Build a Data page and an Analysis page with Flask.
- Calculate county summaries and compare health measures.
- Make charts and let users download results.
- Test the download, filters, database, and charts.



## Interface Plan

We plan to make a two page Flask website. Huu Tinh built the Data page so users can download the CSV, see when it was last downloaded, how many counties are saved, and browse county records by state. Ramjot built the Analysis page so users can choose a state, county, and health measure, see summaries, and view charts. Both pages use the same SQLite database and link to eachother

The Data page has a Download CDC button, a state dropdown, a Show Counties button, and a link to the Analysis page. The Analysis page hasa link back to the Data page, a state dropdown, a county dropdown, a health measrue dropdown, an actual or age-adjusted estimate selector, a Submit button, a Reset Button, a Download Results link for a ranked CSV, and a Download Chart link under each of the four charts. If no data has been downloaded, the Analysis page displays a message directing users to first go to the Data page.



## Data Collection and Storage Plan (Author 1: Huu Tinh Nguyen)

I will make the program download the county CSV from the public CDC PLACES dataset at https://data.cdc.gov/d/i46a-9kgh. I will keep a copy of the original download and record the source and date. I will use the supplied CSV to test the import first.

The supplied file has 3,143 county rows and 167 columns. I will check for required columns and duplicate county FIPS codes. I will store FIPS codes as text so leading zeroes stay intact, remove commas before converting population values to numbers, and keep blank estimates as missing values instead of turning them into zeroes.

I plan to use Python's sqlite3 library. One table will store county names, states, FIPS codes, and populations. A second table will store health measures, estimates, and confidence intervals for each county. The import will report invalid data and avoid creating duplicate records when the file is downloaded again.




## Data Analysis and Visualization Plan (Author 2: Ramjot Dhillon)

I will focus on obesity, diabetes, and physical inactivity, and all statistics and charts will only include counties in the selected state. For a selected state and measure, I plan to calculate the number of counties with data, the number with missing values, and the mean, median, lowest, and highest available estimates. I will label county averages clearly because they are not the same as an official state estimate.

I plan to use SciPy to calculate the correlation and p-value between depression and obesity, depression and physical inactivity, and short sleep and depression. The analysis page will explain whether a relationship is present and significant. For each comparison, I will only use counties with both values and report how many were excluded. 

I plan to use Matplotlib to make a county comparison chart, a histogram, and scatterplots with the user's county marked on each chart. Related scatterplots, such as depression vs obesity, depression vs physical inactivity, and short sleep vs depression, will be shown side by side so users can see whether the measures have any patterns. Each chart will be labeled with the measure, type of estimate, and number of counties included and excluded. I will treat the results as county level patterns, not as proof of cause and effect.


## Data Source

CDC PLACES: County Data (GIS Friendly Format), 2025 release
https://catalog.data.gov/dataset/places-county-data-gis-friendly-format-2025-release-ddbcc


