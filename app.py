from flask import Flask, render_template, request
import folium

app = Flask(__name__)

# Sample campus points (name and coordinates)
locations = {
    "Library": (17.7820, 83.3771),
    "Admin Office": (17.7825, 83.3775),
    "Classroom A": (17.7830, 83.3780),
    "Cafeteria": (17.7835, 83.3785),
}

def create_map(start=None, end=None):
    # Center map on campus area
    m = folium.Map(location=[17.7820, 83.3771], zoom_start=17)

    # Add markers for locations
    for name, coord in locations.items():
        folium.Marker(coord, popup=name).add_to(m)

    # If start and end selected, draw a direct line (simple path)
    if start and end and start in locations and end in locations:
        folium.PolyLine(locations=[locations[start], locations[end]], color="blue").add_to(m)

    return m._repr_html_()

@app.route("/", methods=["GET", "POST"])
def index():
    start = None
    end = None
    if request.method == "POST":
        start = request.form.get("start_location")
        end = request.form.get("end_location")
    campus_map = create_map(start, end)
    return render_template("index.html", map=campus_map, locations=locations.keys(), start=start, end=end)

if __name__ == "__main__":
    app.run(debug=True)
