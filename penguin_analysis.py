
import csv

def read_data(filename):
    data = []

    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            data.append(row)

    return data


def calculate_average_mass(data):
    species_masses = {}

    for penguin in data:
        species = penguin["species"]
        mass = penguin["body_mass_g"]

        if mass == "" or mass == "NA":
            continue

        mass = float(mass)

        if species not in species_masses:
            species_masses[species] = []

        species_masses[species].append(mass)

    averages = {}

    for species, masses in species_masses.items():
        averages[species] = sum(masses) / len(masses)

    return averages


def save_results(results, filename):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["species", "average_body_mass_g"])

        for species, average in results.items():
            writer.writerow([species, round(average, 2)])


def main():
    data = read_data("penguins.csv")
    averages = calculate_average_mass(data)

    save_results(averages, "penguin_averages.csv")

    print("Average body mass by penguin species:")

    for species, average in averages.items():
        print(species, round(average, 2), "grams")

    print("\nResults saved to penguin_averages.csv")


main()
