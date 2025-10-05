import csv

with open('data/koi_data.csv', mode='r', newline='') as f:              # Read CSV as f
    with open('data/koi_data_FIXED.csv', mode='w') as g:                # Create/Write CSV as g
        reader = csv.reader(f)                                              # Reader per row
        writer = csv.writer(g)                                              # Writer per row

        for row in reader:                                              # Skips unnecessary info (rows that start '#')
            if not row or row[0].startswith('#'):
                continue

            header = row
            break

        columnNumber_to_columnName = {columnNumber: columnName for columnNumber, columnName in enumerate(header)}   # Dictionary number to name
        columnName_to_columnNumber = {columnName: columnNumber for columnNumber, columnName in enumerate(header)}   # Dictionary name to number

        for dataRow in reader:                                          # Which data we want to extract
            keplerStatus = dataRow[columnName_to_columnNumber['koi_disposition']]           # Is it a confirmed exoplanet?
            keplerTransitDuration = dataRow[columnName_to_columnNumber['koi_duration']]     # Transit duration
            keplerStellarRadius = dataRow[columnName_to_columnNumber['koi_srad']]           # Stellar radius
            keplerOrbitalPeriod = dataRow[columnName_to_columnNumber['koi_period']]         # Orbital period
            keplerTransitDepth = dataRow[columnName_to_columnNumber['koi_depth']]           # Planet transit depth
            keplerPlanetaryRadius = dataRow[columnName_to_columnNumber['koi_prad']]         # Planetary radii
            keplerEquilibriumTemperature = dataRow[columnName_to_columnNumber['koi_teq']]   # Equilibrium temperature
            keplerInsolationFlux = dataRow[columnName_to_columnNumber['koi_insol']]         # Insolation flux
            keplerTransitToSignal = dataRow[columnName_to_columnNumber['koi_model_snr']]    # Transit-to-Signal noise

            if keplerStatus == 'CONFIRMED':                             # String to boolean. Classify if exoplanet or not
                isConfirmed = 1
            else:
                isConfirmed = 0
            
            finalRow = [                                                # Row with the important data
                keplerTransitDuration,
                keplerStellarRadius,
                keplerOrbitalPeriod,
                keplerTransitDepth,
                keplerPlanetaryRadius,
                keplerEquilibriumTemperature,
                keplerInsolationFlux,
                keplerTransitToSignal,
                isConfirmed
            ]

            if '' in finalRow:                                          # Skip rows with missing info
                continue
            
            writer.writerow(finalRow)