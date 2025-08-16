from fastapi import FastAPI
from pydantic import BaseModel, ValidationError, validator

app = FastAPI()

class Producto(BaseModel):
    nombre: str
    precio: float
    descripcion: str

    from pydantic import field_validator

    @field_validator('nombre', 'descripcion')
    def no_vacio(cls, v):
        if not v or not v.strip():
            raise ValueError('El campo no puede estar vacío')
        return v

    @validator('precio')
    def precio_positivo(cls, v):
        if v <= 0:
            raise ValueError('El precio debe ser mayor a cero')
        return v

@app.post('/productos')
def crear_producto(producto: Producto):
    return {"mensaje": "Producto registrado exitosamente", "producto": producto}
