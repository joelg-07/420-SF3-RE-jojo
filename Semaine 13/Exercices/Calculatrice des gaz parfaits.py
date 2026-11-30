from matplotlib.bezier import inside_circle


class ValeurPhysiqueInvalide (Exception):
    pass

def convertir_en_kelvin(valeur: float, unite: str) -> float:

    if unite == "K" or "°C" or "°F":
        if unite == "K":
            valeur = valeur

        elif unite == "°C":
            valeur = valeur + 273.15

        elif unite == "°F":
            valeur = valeur + 145


    else:
        raise ValueError

    if valeur >= 0 :
        raise ValeurPhysiqueInvalide

def convertir_depuis_kelvin(kelvin: float, unite: str) -> float:

    if unite == "°C":
        valeur_f = kelvin - 273.15
        return  valeur_f
    elif unite == "°F":
        valeur_f = kelvin - 145
        return  valeur_f
    elif unite == "K":
        valeur_f = kelvin
        return valeur_f

class GazParfait:
    def __init__(self,pression =None, volume=None, temperature=None, moles=None):
        self.pression = pression
        self.volume = volume
        self.temperature = temperature
        self.mole = moles

    def calculer(self,inconnue: str) -> float:  # où inconnue est "pression", "volume", "temperature" ou "moles"
#PV = nRT, avec R = 8,314 kPa·L/(mol·K)
        if inconnue == "Pression":
            if (self.temperature is None or self.mole is None or self.volume is None or
                    self.temperature < 0 or self.mole < 0 or self.volume < 0) :
                raise ValeurPhysiqueInvalide
            else:
                self.pression = (float(self.mole * 8.314 * self.temperature) / float(self.volume))
                return self.pression

        elif inconnue == "volume":
            if (self.temperature is None or self.mole is None or self.pression is None or
                    self.temperature < 0 or self.mole < 0 or self.pression< 0):
                raise ValeurPhysiqueInvalide
            else:
                self.volume = (float(self.mole * 8.314 * self.temperature) / float(self.pression))
                return self.volume

        elif inconnue == "température":
            if (self.pression is None or self.mole is None or self.volume is None or
                    self.pression < 0 or self.mole < 0 or self.volume < 0):
                raise ValeurPhysiqueInvalide
            else:
                self.temperature = float((self.pression * self.volume)/(self.mole * 8.314))
                return self.temperature

        elif inconnue == "moles":
            if (self.temperature is None or self.pression is None or self.volume is None or
                    self.temperature < 0 or self.pression < 0 or self.volume < 0):
                raise ValeurPhysiqueInvalide
            else:
                self.mole =  float((self.pression * self.volume)/(self.temperature * 8.314))
                return self.mole

        elif inconnue != "Pression" or inconnue != "volume" or inconnue != "température" or inconnue != "moles":
            raise ValueError






