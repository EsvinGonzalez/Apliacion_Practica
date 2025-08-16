import requests

url = "http://127.0.0.1:8000/productos"

# Ejemplo de producto válido
producto = {
    "nombre": "Mouse",
    "precio": 15.99,
    "descripcion": "Mouse óptico USB"
}

response = requests.post(url, json=producto)
print("Respuesta válida:", response.json())

# Ejemplo de producto inválido
producto_invalido = {
    "nombre": "",
    "precio": -10,
    "descripcion": ""
}

response = requests.post(url, json=producto_invalido)
print("Respuesta inválida:", response.json())
