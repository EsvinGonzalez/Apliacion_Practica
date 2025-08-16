from pydantic import BaseModel, ValidationError, field_validator

class Producto(BaseModel):
    nombre: str
    precio: float
    descripcion: str

    @field_validator('nombre', 'descripcion')
    def no_vacio(cls, v):
        if not v or not v.strip():
            raise ValueError('El campo no puede estar vacío')
        return v

    @field_validator('precio')
    def precio_positivo(cls, v):
        if v <= 0:
            raise ValueError('El precio debe ser mayor a cero')
        return v


try:
    producto = Producto(nombre='Laptop', precio=1200.50, descripcion='Portátil de alto rendimiento')
    print(producto)
except ValidationError as e:
    print(e)

try:
    producto_invalido = Producto(nombre='', precio=-5, descripcion='')
except ValidationError as e:
    print('Errores de validación:')
    print(e)
