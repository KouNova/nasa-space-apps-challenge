from django.db import models

class Body(models.Model):
    keplerTransitDuration = models.FloatField()
    keplerStellarRadius = models.FloatField()
    keplerOrbitalPeriod = models.FloatField()
    keplerTransitDepth = models.FloatField()
    keplerPlanetaryRadius = models.FloatField()
    keplerEquilibriumTemperature = models.FloatField()
    keplerInsolationFlux = models.FloatField()
    keplerTransitToSignal = models.FloatField()
