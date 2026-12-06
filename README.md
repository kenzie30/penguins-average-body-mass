Penguins Average Body Mass

Project Description

This Python project uses the Palmer Penguins dataset from Kaggle to calculate the average body mass of each penguin species.

Problem My Program Solves

My program answers the question: What is the average body mass of each penguin species?

It reads the penguin data, groups the body mass measurements by species, calculates the average for each species, and saves the results in a new CSV file. Missing body mass values are skipped.

Functions

* read_data(filename): Reads the penguin dataset from a CSV file.
* group_mass_by_species(data): Groups body mass measurements by penguin species.
* calculate_average_mass(grouped_data): Calculates the average body mass for each species.
* save_results(results, filename): Saves the averages to a new CSV file.
* main(): Runs the program by calling the other functions.

Results

The program calculates these average body masses:

* Adelie: 3700.66 grams
* Gentoo: 5076.02 grams
* Chinstrap: 3733.09 grams

The results are saved in penguin_averages.csv.

Files Included

* penguins_analysis.py — Python program
* penguins.csv — Original Kaggle dataset
* penguin_averages.csv — Program output

How to Run

1. Make sure all three files are in the same folder.
2. Run the Python program.
3. The program will calculate the average body mass for each species and create the output CSV file.

Project Work

This is an individual project. I completed the program and its functions.
