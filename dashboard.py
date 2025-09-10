import fastf1
import pandas as pd
import plotly.express as px

# Enable cache to avoid re-downloading
fastf1.Cache.enable_cache('cache')

# Load a race session (example: Monza 2023 qualifying)
session = fastf1.get_session(2023, 'Monza', 'Q')
session.load()

# Choose a driver and their fastest lap
laps = session.laps.pick_driver('VER')  # Max Verstappen
fastest_lap = laps.pick_fastest()

# Get telemetry and add distance data
telemetry = fastest_lap.get_telemetry().add_distance()

# Plot speed over distance
fig = px.line(telemetry, x='Distance', y='Speed', title='Verstappen - Speed over Distance (Monza 2023 Q)')
fig.update_layout(xaxis_title='Distance (m)', yaxis_title='Speed (km/h)')
fig.show()
