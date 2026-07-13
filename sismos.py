import requests
from datetime import datetime
print("===============================")
print("         SISMOS                ")
print("===============================")
url = "https://earthquake.usgs.gov/fdsnws/event/1/query"
params = {
    "format":"geojson",
    "minlatitude":"-56.0", #Punto más extremo al sur de Chile
    "maxlatitude":"-17.5", #Punto más extremo al norte de Chile
    "minlongitude":"-76.0", #punto más al oeste en el pacífico
    "maxlongitude":"-66.0",#punto más al este en la cordillera
    "limit":"20" # traer los últimos 20 sismos
}
try:
    res = requests.get(url,params=params,timeout=10)
    datos = res.json()
    sismos = datos.get("features",[])
    print(f"\n{'MAGNITUD':<9} | {'HORA LOCAL':<18} | {'UBICACIÓN'}")
    print("-"*65)
    for sismo in sismos:
        prop = sismo["properties"]
        mag = prop["mag"]
        lugar = prop["place"]
        
        timestamp = prop["time"] / 1000
        fecha = datetime.utcfromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M')
        mag_str = f"{mag:.1f}" if mag is not None else "N/A"
        print(f"{mag_str:<9} | {fecha:<18} | {lugar}")
except Exception as e:
    print(f"Error: {e}")