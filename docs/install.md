# Installing QGIS (Windows)

This project targets the **QGIS Long Term Release (LTR)**, which is the most stable line and
the safest choice for client/contract work.

## Option A — winget (recommended, no clicking)

```powershell
winget install --id OSGeo.QGIS_LTR --source winget --accept-package-agreements --accept-source-agreements
```

This installs QGIS LTR (3.44.x at time of writing) to `C:\Program Files\QGIS <version>\`.

## Option B — standalone installer

1. Go to https://qgis.org/download/.
2. Under **Long Term Version for Windows**, download the standalone installer.
3. Run it and accept the defaults.

## Verify the install

1. Launch **QGIS Desktop** from the Start menu.
2. Confirm these are present (they ship by default):
   - **Browser panel > XYZ Tiles** (used to add the satellite basemap).
   - **Processing Toolbox** (`Processing > Toolbox`, or `Ctrl+Alt+T`) — used for QA.
   - **Python Console** (`Plugins > Python Console`, or `Ctrl+Alt+P`) — used to run the
     scripts in `scripts/`.
3. Check the QGIS version with `Help > About`.

## Add the satellite basemap (XYZ Tiles)

1. In the **Browser** panel, right-click **XYZ Tiles > New Connection**.
2. Name: `Esri World Imagery`
3. URL:
   ```
   https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}
   ```
4. Max Zoom Level: `19`, click **OK**, then drag the new connection onto the map canvas.

> Attribution to include on any layout/export:
> *Source: Esri, Maxar, Earthstar Geographics, and the GIS User Community.*
>
> For an openly-licensed alternative, use **OpenAerialMap** (https://openaerialmap.org/).
