from neo4j import GraphDatabase

# Configuración de tu base de datos Neo4j
uri = "neo4j:// 192.168.1.14:7687"  # Asegúrate de que esta es la URI correcta
username = "neo4j"
password = "12345678" # ¡Cámbiala por tu contraseña real!

try:
    # Intenta crear un driver y una sesión
    driver = GraphDatabase.driver(uri, auth=(username, password))
    driver.verify_connectivity()

    # Si no hay errores, la conexión fue exitosa
    print("¡Conexión exitosa a la base de datos Neo4j! ✅")
    
    # Cierra el driver después de usarlo
    driver.close()

except Exception as e:
    # Si hay un error, imprímelo para diagnosticar
    print(f"❌ Error al conectar a Neo4j: {e}")