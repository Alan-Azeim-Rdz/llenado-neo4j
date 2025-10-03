import json
from neo4j import GraphDatabase
import os

# Configuración de tu base de datos Neo4j
uri = "neo4j:// 192.168.1.14:7687"  # Cambia esto por la URI de tu servidor
username = "neo4j"
password = "12345678" # ¡Cambia esto!

# Ruta donde se encuentran tus archivos JSON
json_directory = "C:/Users/Lux/articulos_divididos_con_titulo"

driver = GraphDatabase.driver(uri, auth=(username, password))

# El código que ejecuta las consultas se mueve a una función
def import_json_file(file_path):
    with driver.session() as session:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        graph_data = data.get('graph_data', {})
        nodes = graph_data.get('nodes', [])
        relationships = graph_data.get('relationships', [])
        
        # Inicia una transacción para agrupar las consultas
        with session.begin_transaction() as tx:
            # Crear nodos
            for node in nodes:
                node_id = node['id']
                label = node['label']
                properties = node['properties']
                
                cypher_query_node = (
                    f"MERGE (n:{label} {{id: $node_id}})"
                    "SET n += $properties"
                )
                tx.run(cypher_query_node, node_id=node_id, properties=properties)
            
            # Crear relaciones
            for rel in relationships:
                source_id = rel['source']
                target_id = rel['target']
                rel_type = rel['type']
                
                cypher_query_rel = (
                    f"MATCH (a), (b) "
                    "WHERE a.id = $source_id AND b.id = $target_id "
                    f"MERGE (a)-[r:{rel_type}]->(b)"
                )
                tx.run(cypher_query_rel, source_id=source_id, target_id=target_id)
        
        print(f"Archivo {os.path.basename(file_path)} importado exitosamente.")

if __name__ == "__main__":
    try:
        driver.verify_connectivity()
        print("¡Conexión exitosa a la base de datos Neo4j! ✅")

        file_list = [os.path.join(json_directory, f) for f in os.listdir(json_directory) if f.endswith('.json')]
        
        for file_path in file_list:
            try:
                import_json_file(file_path)
            except Exception as e:
                print(f"❌ Error al importar el archivo {os.path.basename(file_path)}: {e}")

    except Exception as e:
        print(f"❌ Error al conectar a Neo4j: {e}")
    finally:
        driver.close()