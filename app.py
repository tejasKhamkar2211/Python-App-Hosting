
from flask import Flask, render_template

app = Flask(__name__)

animals = [
    {
        "name": "Bengal Tiger",
        "category": "Mammal",
        "scientific": "Panthera tigris",
        "habitat": "Forests of India",
        "fact": "Every tiger has a unique stripe pattern.",
        "image": "https://images.unsplash.com/photo-1561731216-c3a4d99437d5?w=600"
    },
    {
        "name": "African Elephant",
        "category": "Mammal",
        "scientific": "Loxodonta africana",
        "habitat": "African Savannas",
        "fact": "Elephants communicate using low-frequency sounds.",
        "image": "https://images.unsplash.com/photo-1557050543-4d5f4e07ef46?w=600"
    },
    {
        "name": "Red Panda",
        "category": "Mammal",
        "scientific": "Ailurus fulgens",
        "habitat": "Himalayan Forests",
        "fact": "Red pandas spend most of their time in trees.",
        "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQkYHvmMfE2_HhUHaSWK17JdhoOqDF-fL9D_m2ZH5BjZA&s=10"
    },
    {
        "name": "Snow Leopard",
        "category": "Mammal",
        "scientific": "Panthera uncia",
        "habitat": "Central Asian Mountains",
        "fact": "Its long tail helps maintain balance.",
        "image": "https://images.unsplash.com/photo-1516934024742-b461fba47600?w=600"
    },
    {
        "name": "Scarlet Macaw",
        "category": "Bird",
        "scientific": "Ara macao",
        "habitat": "Central and South American Rainforests",
        "fact": "Scarlet macaws can live for several decades.",
        "image": "https://images.unsplash.com/photo-1552728089-57bdde30beb3?w=600"
    },
    {
        "name": "Dolphin",
        "category": "Marine Life",
        "scientific": "Delphinidae",
        "habitat": "Oceans Worldwide",
        "fact": "Dolphins use echolocation to navigate.",
        "image": "https://images.unsplash.com/photo-1607153333879-c174d265f1d2?w=600"
    },
    {
        "name": "Green Sea Turtle",
        "category": "Reptile",
        "scientific": "Chelonia mydas",
        "habitat": "Tropical and Subtropical Oceans",
        "fact": "Green sea turtles can migrate long distances.",
        "image": "https://images.unsplash.com/photo-1437622368342-7a3d73a34c8f?w=600"
    },
    {
        "name": "Lion",
        "category": "Mammal",
        "scientific": "Panthera leo",
        "habitat": "African Grasslands",
        "fact": "Lions are the only truly social big cats.",
        "image": "https://images.unsplash.com/photo-1546182990-dffeafbe841d?w=600"
    }
]

@app.route("/")
def hello_world():
    return render_template("index.html", animals=animals)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
