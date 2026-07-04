# Open Source INTelligence

liens =

- <https://www.youtube.com/watch?v=VlTn5AB5SJE>
  
## SOCMINT

- <https://github.com/sherlock-project/sherlock>
- <https://whatsmyname.me/>

## Email

<https://epieos.com/>

Check if email is attached to online account: <https://github.com/megadose/holehe>
  => utilisee la fonction email oublié pour savoir si un compte existe
    - si email inconnu = pas de compte
    - si email envoyé, possiblement un compte

## Parttern of Life - PoL

Déterminer une zone géographique de vie grâce aux habitudes de vie d'une personne

## GEOINT

- google earth
- <https://overpass-turbo.eu/>
  => affiche tous les arrêts de bus lyonnais

```
node
  ["network" = "TCL"drinking_water]
  ["highway" = "bus_stop"]
  ({{bbox}});
out;
```

- calcuer les distances avec les ombres projetté : <https://www.suncalc.org/>
 => récupérer les meta données de la photo
 `exiftool img.jpg`
