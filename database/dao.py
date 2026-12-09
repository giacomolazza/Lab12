from database.DB_connect import DBConnect
from model.magazzino import Magazzino
from model.collegamento import Collegamento


class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    @staticmethod
    def get_all_magazzini():
        conn = DBConnect.get_connection()
        result = {}
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM magazzino"
        cursor.execute(query)
        for row in cursor:
            result[row["id"]] = Magazzino(**row)
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_all_collegamenti():
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """SELECT id_magazzino1 as m1,id_magazzino2 as m2, distanza, tipo_strada, anno
                    FROM rotta
                """
        cursor.execute(query)
        for row in cursor:
            magazzino = Collegamento(**row)
            result.append(magazzino)
        cursor.close()
        conn.close()
        return result

