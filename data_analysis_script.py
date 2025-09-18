import pandas as pd
import math

def calculate_species_richness(data):
    """
    Calculates species richness from a given dataset.
    Assumes 'data' is a pandas DataFrame with a 'species' column.
    """
    if 'species' not in data.columns:
        raise ValueError("DataFrame must contain a 'species' column.")
    return len(set(data['species']))

def calculate_species_evenness(data):
    """
    Calculates Pielou's species evenness from a given dataset.
    Assumes 'data' is a pandas DataFrame with a 'species' column.
    """
    if 'species' not in data.columns:
        raise ValueError("DataFrame must contain a 'species' column.")

    species_counts = data['species'].value_counts()
    total_individuals = species_counts.sum()
    num_species = len(species_counts)

    if num_species == 0:
        return 0.0

    # Shannon-Weaver index (H')
    shannon_index = 0.0
    for count in species_counts:
        proportion = count / total_individuals
        shannon_index -= proportion * math.log(proportion)

    # Pielou's Evenness (J') = H' / ln(S)
    if num_species == 1:
        return 1.0 # If only one species, it's perfectly even
    else:
        return shannon_index / math.log(num_species)

# Example Usage (assuming a DataFrame 'df' is loaded elsewhere):
# df = pd.DataFrame({'species': ['A', 'B', 'A', 'C', 'B', 'A'], 'count': [1,1,1,1,1,1]})
# richness = calculate_species_richness(df)
# evenness = calculate_species_evenness(df)
# print(f"Species Richness: {richness}")
# print(f"Species Evenness: {evenness}")
