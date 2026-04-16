# Programa para recolectar datos 
nombres = ["deyaneris" "maicoll" "esteban" "heidy" "lorenzo"]
edades = [15, 14, 14, 15, 16]
musica = ["vallenato" "vallenato" "pop" "blessd" "trap"]
promedio_edades = sum(edades) / len(edades)
print("promedio de edades:", promedio_edades)
mayores_15 = [edad for edad in edades if edad > 15]
print("edades mayores de 15:", mayores_15)
vallenato = [m for m in musica if m == "vallenato"]
cantidad_vallenato = len (vallenato)
print("personas que prefieren vallenato:", cantidad_vallenato)