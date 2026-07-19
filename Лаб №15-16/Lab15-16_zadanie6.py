import urllib.request

url = "https://assets.science.nasa.gov/content/dam/science/psd/mars/downloadable_items/3/7/37983_mars-globe-valles-marineris-enhanced.jpg"

response = urllib.request.urlopen(url)
image = response.read()

with open("mars.jpg", "wb") as file:
    file.write(image)

print("Файл mars.jpg сохранён")