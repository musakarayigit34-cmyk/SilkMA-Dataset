# SilkMA Dataset

Silkworms produce silk cocoons composed of two proteins: fibroin and sericin. To prepare methacrylated silk fibroin (SilkMA), these proteins must first be separated as thoroughly as possible to obtain pure fibroin; pure fibroin is widely used in materials science and tissue engineering due to its biocompatibility and high mechanical strength. The synthesis process for SilkMA depends on numerous parameters, including temperature, pH, chemical agents, washing methods, agitation and processing duration. SilkMA dataset was compiled from the literature and analyzed using a machine learning regression approach. Variables such as processing duration, chemical agents and temperature were defined as inputs, while the degree of methacrylation (DoM) was set as the output.

# Regression Dataset for the Synthesis of Methacrylated Silk Fibroin (SilkMA)

The SilkMA dataset consists of a total of 112 observations related to the synthesis process, comprising 14 input features and 1 output (target) feature. The variables in the SilkMA dataset are presented below:

degumming_amount(Input): It indicates the amount of raw silk used in the degumming process, expressed in grams (g).

degumming_time(Input): It indicates the duration, in minutes (min), for which silk is subjected to the degumming process.

degumming_chemical(Input): It refers to the molar concentration (M) of the primary chemical used in the degumming process.

silk_fibroin_ratio(Input): It is the proportion of silk fibroin used in the solution, expressed as a percentage (%).

solution_temperature(Input): It refers to the temperature, expressed in °C, applied during the dissolution of silk fibroin in a solvent.

solution_time(Input): It indicates the duration, in hours (h), applied for dissolving silk fibroin in a solvent.

methacrylation_chemical(Input): The type of chemical used for the methacrylation of silk fibroin is expressed using the code "GMA:0, MA=1".

methacrylation_amount(Input): It expresses the amount of methacrylation agent used in the methacrylation reaction in terms of millimoles per gram of silk fibroin (mmol/g).

reaction_temperature(Input): Indicates the temperature at which the methacrylation reaction is carried out, expressed in °C.

stirring_speed(Input): It expresses the stirring speed applied during the methacrylation reaction in terms of revolutions per minute (rpm).

reaction_time(Input): It expresses the total duration of the methacrylation reaction in hours (h).

dialysis_time(Input): It indicates, in days, the duration of the dialysis process carried out to remove free chemicals and low-molecular-weight components following the reaction.

MWCO_Lower(Input): Lower Molecular Weight Cut-Off, refers to the lower limit of the molecular weight cut-off range of a dialysis membrane, expressed in kDa (kilodaltons).

MWCO_Upper(Input): Upper Molecular Weight Cut-Off, refers to the upper limit of the molecular weight cut-off range for a dialysis membrane, expressed in kDa (kilodaltons).

degree of methacrylation (Output): It expresses, as a percentage (%), the proportion of functional groups on silk fibroin that have been modified via methacrylation.

# Proposed Algorithm

This repository includes the Python implementation of the proposed machine learning algorithm.

# Requirements

Numpy
Pandas
Scikit-learn

# Note

In the SilkMA synthesis dataset, compiled from the literature, missing observations arose because the source articles did not consistently report all synthesis parameters. Based on the assumption that these omissions largely occurred because certain parameters were not explicitly stated as they are considered standard protocol the missing values ​​were imputed using the most frequently occurring value (mode) for each respective variable. Gaps that are not addressed in the articles but are necessary for machine learning algorithms to function have been filled in the dataset and marked in red.
