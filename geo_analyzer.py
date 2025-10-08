import folium
import pandas as pd

# Load CSV
df = pd.read_csv('pme_feminina_curitiba.csv')

# Create map centered on Batel
m = folium.Map(location=[-25.4395, -49.2767], zoom_start=14)

# Add markers for each bairro
for idx, row in df.iterrows():
    folium.CircleMarker(
        location=[row['lat'], row['lon']],
        radius=row['pme_feminina'] / 10,  # Scale radius
        popup=f"{row['bairro']}: {row['pme_feminina']} PMEs femininas",
        color='blue',
        fill=True,
        fill_color='blue'
    ).add_to(m)

# Save map
m.save('mapa_pme_curitiba.html')
print("Mapa salvo como mapa_pme_curitiba.html")