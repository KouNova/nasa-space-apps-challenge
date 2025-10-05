from django.shortcuts import render
from django.utils.datastructures import MultiValueDictKeyError
from django.db.models import ProtectedError

from django.shortcuts import render
from django.http import HttpResponse
import csv
import io

from web.models import *

from scripts import predict



#from Scripts.Funciones import strToList, flipDispo, flipHorario

def index(request):
    output = None
    if request.method == 'POST':
        # Retrieve file from the POST request
        csv_file = request.FILES.get('csv_file')
        print("test")
       
            # Decode file (convert binary to text)
        data = csv_file.read().decode('utf-8')

        # Use StringIO to treat the string as a file
        io_string = io.StringIO(data)

        # Read CSV using Python’s csv library
        reader = csv.reader(io_string, delimiter=',', quotechar='"')

        # Example: store rows in a list
        rows = []
        for row in reader:
            rows.append(row)
        print(rows)
        # Example: You can now process the rows or save them in the DB
        for row in rows:
            data, output = predict.predictExoplanet(float(row[0]),
                                                    float(row[1]),
                                                    float(row[2]),
                                                    float(row[3]),
                                                    float(row[4]),
                                                    float(row[5]),
                                                    float(row[6]),
                                                    float(row[7]))
            data.append(int(output))
            print(data)
            

      

    try:
        objectItem = Body(keplerTransitDuration = float(request.GET['txt_transit_duration']),
                          keplerStellarRadius = float(request.GET['txt_stellar_radius']),
                          keplerOrbitalPeriod = float(request.GET['txt_orbital_period']),
                          keplerTransitDepth = float(request.GET['txt_transit_depth']),
                          keplerPlanetaryRadius = float(request.GET['txt_planetary_radius']),
                          keplerEquilibriumTemperature = float(request.GET['txt_equilibrium_temperature']),
                          keplerInsolationFlux = float(request.GET['txt_insolation_flux']),
                          keplerTransitToSignal = float(request.GET['txt_transit_to_signal']))
        
        data, output = predict.predictExoplanet(objectItem.keplerTransitDuration,
                                                objectItem.keplerStellarRadius,
                                                objectItem.keplerOrbitalPeriod,
                                                objectItem.keplerTransitDepth,
                                                objectItem.keplerPlanetaryRadius,
                                                objectItem.keplerEquilibriumTemperature,
                                                objectItem.keplerInsolationFlux,
                                                objectItem.keplerTransitToSignal)
        print(data)
    except MultiValueDictKeyError:
        print("data incomplete")
        pass

    if output == 0:
        output = "Body is not an exoplanet"
    elif output == 1:
        output = "Body is an exoplanet"
    else:
        data = None
    
    return render(request, "Home.html", {'body': data, 'prediction': output})

