class Producto:
    def __init__(self,descripcion,tipo,estado,cantidad):
        self.descripcion = descripcion
        self.tipo = tipo
        self.estado = estado
        self.cantidad = cantidad

    def __str__(self):
        return " Descrip: {:<6} | Tipo: {:<3} | Estado: {:<3} | Cant: {:<8} " .format(self.descripcion, self.tipo, self.estado, self.cantidad)

def generar_linea(prod):
    linea = prod.descripcion + ";" + str(prod.tipo) + ";"
    linea += str(prod.estado) + ";" + str(prod.cantidad) + "\n"
    return linea

def procesar_linea(linea):
    partes = linea.split(";")
    desc = partes[0]
    tipo = int(partes[1])
    estado = int(partes[2])
    cantidad = int(partes[3])

    prod = Producto(desc, tipo, estado, cantidad)
    return prod




if __name__ == '__main__':
   p  = Producto("Agua 1.4 lt", 2, 0, 500)
   print(p)
   linea = generar_linea(p)
   print(linea) 
   print(procesar_linea(linea))