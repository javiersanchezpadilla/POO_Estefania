import folium
import folium.folium

azores = folium.folium.Map(location=(38, -27),
                  zoom_start=6).save("Salida.html")