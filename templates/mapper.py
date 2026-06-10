#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)

for row in reader:
    # Skip empty lines or the header row
    if not row or row[0] == 'id':
        continue
        
    try:
        id_eleccion = row[3].strip()
        id_ubigeo = row[4].strip()
        id_agrupacion = row[17].strip()
        partido_nombre = row[18].strip()
        votos_raw = row[19].strip()
        
        votos = int(votos_raw) if votos_raw else 0
        
        # Extract the Region ID
        if len(id_ubigeo) > 4:
            region = id_ubigeo[:-4]
        else:
            region = "Invalido" 
        
        # Emit Regional Count -> "idEleccion,Region,idAgrupacion,Nombre \t Votos"
        print(f"{id_eleccion},{region},{id_agrupacion},{partido_nombre}\t{votos}")
        
        # Emit National Count -> "idEleccion,Nacional,idAgrupacion,Nombre \t Votos"
        print(f"{id_eleccion},Nacional,{id_agrupacion},{partido_nombre}\t{votos}")
            
    except IndexError:
        continue
    except ValueError:
        continue
