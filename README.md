# Groot Arsenaal, Bergen op Zoom – FreeCAD-model

<a href="https://nelleke-3d-modelleke.github.io/groot-arsenaal/"><img src="https://raw.githubusercontent.com/nelleke-3d-modelleke/.github/main/profile/beeld/logo.png" align="right" width="130" alt="Nelleke 3D Modelleke"></a>

**[Vlieg rond dit model in je browser](https://nelleke-3d-modelleke.github.io/groot-arsenaal/)**

![groot-arsenaal](renders/geheel.png)

Wapenmagazijn van de vesting uit 1764, ontworpen door B.I. de Roy, Rijtuigweg 44. Vanaf 1880 infanteriekazerne, nu kantoor- en horecaruimte. Rijksmonument 531079. Alleen de buitenkant, in de staat van na de restauratie van rond 2012.

- `model/Groot_Arsenaal.FCStd` – mm; x = langs de havengevel naar het oostzuidoosten, y = het gebouw in, z = 0 = maaiveld (NAP + 3,8 m), oorsprong = midden van de havengevel.
- `scripts/`: `bouw.sh`, `inkleuren.py`, `renders.sh`, `controle_hoogte.py`; `beeldhouwwerk.py` = het reliëf boven de poorten (kroon, leeuwenschild, vaandels, kanonnen, trommels, kogels); `scripts/lokaal/fit2.py` en `gab.py` = het terugrekenen van gevelmaten uit foto's.

## Bronnen
- [Monumentenregister 531079](https://monumentenregister.cultureelerfgoed.nl/monumenten/531079) en [Monumenten in Nederland, DBNL](https://dbnl.org/tekst/sten009monu02_01/sten009monu02_01_0019.php) (geschiedenis)
- Foto's op Wikimedia Commons: [G. Dukker, 1962, en Sergé Technau, 2007, voor de RCE](https://commons.wikimedia.org/wiki/Category:Groot_Arsenaal_(Bergen_op_Zoom)) en [de havengevel in 2012](https://commons.wikimedia.org/wiki/File:Bergen_op_Zoom_-_rijksmonument_531079_-_Rijtuigweg_44_-_Groot_Arsenaal_20120609.jpg)
- PDOK: laserhoogte (AHN), BAG en luchtfoto's 2021-2026

## Maten
- Omtrek (61,6 x 15,7 m) uit de BAG. Het dakvlak aan de pleinzijde ligt in het midden 0,01 tot 0,05 m van de laserhoogte, de nok 0,08 m en de goot 0,03 m.
- Lange gevels en poort uit foto's van 1962 en 2007 samen teruggerekend, de kopgevels uit een foto van 2007. Nauwkeurigheid ca. ± 5 tot 10 cm.
- Dakkapellen, schoorstenen, hek en kademuur uit luchtfoto's en foto's.

## Aangenomen
- Het beeldhouwwerk is met de hand nagetekend van foto's; de diepte is geschat. Beide poorten zijn gelijk, alleen de tekst op de sluitsteen verschilt.
- De precieze hoogte van het hek en de vorm van de poortvleugels aan de Rijtuigweg.
- De technische installatie bij de westelijke kopgevel is weggelaten.
- Het terrein is vlak getekend. Fietsen en bomen in de renders zijn aankleding.

## Licentie
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.nl): vrij te gebruiken en aan te passen met naamsvermelding (*nelleke-3d-modelleke*), niet commercieel. Gemaakt met hulp van Claude.

Uitgezonderd zijn gegevens van anderen, die hun eigen voorwaarden houden: hoogtekaart AHN en BAG (open data), luchtfoto's van Beeldmateriaal.nl via PDOK (CC BY 4.0, uitsnede) en buurpanden 3DBAG (CC BY 4.0, 3D geoinformation / 3DGI).

De foto's in `referentie/` zijn niet opgenomen, omdat de rechten bij de makers liggen.

## Bijwerken
Het FreeCAD-bestand in `model/` is de bron. Na een push leest GitHub het opnieuw in en werkt het de [pagina op de site](https://nelleke-3d-modelleke.github.io/groot-arsenaal/) bij, met de 3D-weergave. De beelden in `renders/` maak je zelf opnieuw met de [tooling](https://github.com/nelleke-3d-modelleke/tooling) (`scene`, daarna `render` of `renders`); FreeCAD en Blender zitten daarin. Let op: `bouw` maakt het model opnieuw uit de scripts en overschrijft wijzigingen die met de hand in FreeCAD zijn gedaan.
